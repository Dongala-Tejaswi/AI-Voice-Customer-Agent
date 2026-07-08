# backend/telephony/vapi_webhook.py

import json
import logging

from llm.prompt import SYSTEM_PROMPT
from rag.retriever import retrieve_answer
from services.order_service import get_order_status
from services.appointment_service import book_appointment
from services.faq_service import get_faq_answer
from telephony.vapi_client import VapiClient
from config.settings import settings

logger = logging.getLogger("voice-agent.vapi")


def _execute_tool(name: str, parameters: dict) -> str:
    try:
        if name == "check_order_status":
            query = parameters.get("user_query", "")
            logger.info("check_order_status called with query: %s", query)
            return get_order_status(query)

        if name == "book_appointment":
            query = parameters.get("user_query", "")
            logger.info("book_appointment called with query: %s", query)
            return book_appointment(query)

        if name == "transfer_to_human":
            reason = parameters.get("reason", "Customer requested a human agent")
            logger.info("transfer_to_human called, reason: %s", reason)
            return (
                f"Transferring you to a human agent now. Reason: {reason}"
            )

        logger.warning("Unknown tool called: %s", name)
        return f"Unknown tool: {name}"
    except Exception as exc:
        logger.exception("Error executing tool '%s': %s", name, exc)
        return f"Error executing {name}: {str(exc)}"


def handle_tool_calls(message: dict) -> dict:
    results = []
    tool_call_list = message.get("toolCallList", [])
    logger.info("handle_tool_calls received %d tool call(s)", len(tool_call_list))

    for tool_call in tool_call_list:
        name = tool_call.get("name", "")
        tool_call_id = tool_call.get("id", "")
        parameters = tool_call.get("parameters", {})

        if isinstance(parameters, str):
            try:
                parameters = json.loads(parameters)
            except json.JSONDecodeError:
                parameters = {"user_query": parameters}

        logger.info("Executing tool '%s' (id=%s) with params: %s", name, tool_call_id, parameters)
        result = _execute_tool(name, parameters)
        logger.info("Tool '%s' result: %s", name, result)
        results.append(
            {
                "name": name,
                "toolCallId": tool_call_id,
                "result": result,
            }
        )

    return {"results": results}


def handle_knowledge_base_request(message: dict) -> dict:
    messages = message.get("messagesOpenAIFormatted", [])
    query = ""

    for msg in reversed(messages):
        if msg.get("role") == "user":
            content = msg.get("content", "")
            if isinstance(content, str):
                query = content
            elif isinstance(content, list):
                query = " ".join(
                    part.get("text", "")
                    for part in content
                    if isinstance(part, dict)
                )
            break

    if not query:
        return {"documents": []}

    chunks = retrieve_answer(query, k=3)
    documents = [
        {
            "content": chunk,
            "similarity": 1.0 - (index * 0.1),
            "uuid": f"doc-{index}",
        }
        for index, chunk in enumerate(chunks)
    ]

    if not documents:
        answer = get_faq_answer(query, [])
        if answer:
            documents = [{"content": answer, "similarity": 0.5, "uuid": "fallback"}]

    return {"documents": documents}


def handle_assistant_request(message: dict) -> dict:
    if settings.VAPI_ASSISTANT_ID:
        return {"assistantId": settings.VAPI_ASSISTANT_ID}

    if not settings.PUBLIC_SERVER_URL:
        return {
            "error": (
                "Server is not configured. "
                "Please set PUBLIC_SERVER_URL and try again."
            )
        }

    client = VapiClient()
    assistant = client.build_assistant_payload(settings.PUBLIC_SERVER_URL)

    call = message.get("call", {})
    customer = call.get("customer", {})
    customer_name = customer.get("name")

    if customer_name:
        assistant["firstMessage"] = (
            f"Hello {customer_name}! Welcome to customer support. "
            "How can I help you today?"
        )

    return {"assistant": assistant}


def handle_vapi_event(message: dict) -> dict | None:
    msg_type = message.get("type", "")

    if msg_type == "tool-calls":
        return handle_tool_calls(message)

    if msg_type == "knowledge-base-request":
        return handle_knowledge_base_request(message)

    if msg_type == "assistant-request":
        return handle_assistant_request(message)

    if msg_type in {
        "status-update",
        "end-of-call-report",
        "transcript",
        "conversation-update",
        "hang",
    }:
        logger.info("Vapi event [%s]: %s", msg_type, _summarize_event(message))
        return {}

    logger.debug("Unhandled Vapi event type: %s", msg_type)
    return {}


def _summarize_event(message: dict) -> str:
    if message.get("type") == "status-update":
        return f"status={message.get('status')}"

    if message.get("type") == "end-of-call-report":
        artifact = message.get("artifact", {})
        transcript = artifact.get("transcript", "")
        preview = transcript[:120] + "..." if len(transcript) > 120 else transcript
        return f"endedReason={message.get('endedReason')} transcript={preview!r}"

    if message.get("type") == "transcript":
        return (
            f"role={message.get('role')} "
            f"transcript={message.get('transcript', '')!r}"
        )

    return "received"
