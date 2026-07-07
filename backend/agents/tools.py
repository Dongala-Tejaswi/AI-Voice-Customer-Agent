# backend/agents/tools.py

from services.order_service import get_order_status
from services.appointment_service import book_appointment
from services.faq_service import get_faq_answer


def order_tool(query: str):
    """
    Order lookup tool
    """
    return get_order_status(query)


def appointment_tool(query: str):
    """
    Appointment booking tool
    """
    return book_appointment(query)


def faq_tool(query: str, context):
    """
    FAQ RAG tool
    """
    return get_faq_answer(query, context)