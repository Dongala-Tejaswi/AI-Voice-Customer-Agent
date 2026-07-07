# backend/agents/graph.py

from agents.tools import order_tool, appointment_tool, faq_tool
from agents.memory import ConversationMemory
from llm.groq_llm import generate_response
from rag.retriever import retrieve_answer
from utils.helpers import detect_intent


class AgentGraph:

    def __init__(self):
        self.memory = ConversationMemory()

    def run(self, session_id: str, user_input: str):
        self.memory.add_user_message(session_id, user_input)

        intent = detect_intent(user_input)
        response = ""

        if intent == "order":
            response = order_tool(user_input)

        elif intent == "appointment":
            response = appointment_tool(user_input)

        elif intent == "faq":
            docs = retrieve_answer(user_input)
            response = faq_tool(user_input, docs)

        else:
            docs = retrieve_answer(user_input)
            context = "\n".join(docs) if docs else ""
            response = generate_response(user_input, context)

        self.memory.add_ai_message(session_id, response)
        return response
