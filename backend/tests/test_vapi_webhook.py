# backend/tests/test_vapi_webhook.py

from telephony.vapi_webhook import (
    handle_tool_calls,
    handle_knowledge_base_request,
    handle_vapi_event,
)


def test_tool_call_order_status():
    message = {
        "type": "tool-calls",
        "toolCallList": [
            {
                "id": "call-1",
                "name": "check_order_status",
                "parameters": {"user_query": "Check order ORD1001"},
            }
        ],
    }

    response = handle_tool_calls(message)

    assert len(response["results"]) == 1
    assert "ORD1001" in response["results"][0]["result"]
    assert response["results"][0]["toolCallId"] == "call-1"


def test_tool_call_book_appointment():
    message = {
        "type": "tool-calls",
        "toolCallList": [
            {
                "id": "call-2",
                "name": "book_appointment",
                "parameters": {"user_query": "Book an appointment for Monday"},
            }
        ],
    }

    response = handle_tool_calls(message)

    assert "appointment" in response["results"][0]["result"].lower()


def test_knowledge_base_request():
    message = {
        "type": "knowledge-base-request",
        "messagesOpenAIFormatted": [
            {"role": "user", "content": "What is your refund policy?"},
        ],
    }

    response = handle_knowledge_base_request(message)

    assert "documents" in response
    assert isinstance(response["documents"], list)


def test_status_update_is_acknowledged():
    response = handle_vapi_event(
        {"type": "status-update", "status": "ended"}
    )
    assert response == {}
