# backend/agents/voice_agent.py

from speech.deepgram_stt import transcribe_audio
from speech.elevenlabs_tts import text_to_speech

from rag.retriever import retrieve_answer

from services.order_service import get_order_status
from services.appointment_service import book_appointment
from services.faq_service import get_faq_answer

from llm.groq_llm import generate_response

from utils.helpers import detect_intent


class VoiceAgent:

    def __init__(self):
        self.conversation_memory = {}

    def handle_new_call(self, caller_number: str):
        welcome_text = (
            "Hello! Welcome to customer support. "
            "How can I help you today?"
        )
        audio_url = text_to_speech(welcome_text)

        return {
            "message": welcome_text,
            "audio_url": audio_url,
            "caller": caller_number,
        }

    def _route_intent(self, user_text: str):
        intent = detect_intent(user_text)
        rag_context = retrieve_answer(user_text)

        if intent == "order":
            response_text = get_order_status(user_text)
        elif intent == "appointment":
            response_text = book_appointment(user_text)
        elif intent == "faq":
            response_text = get_faq_answer(user_text, rag_context)
        else:
            context = "\n".join(rag_context) if rag_context else ""
            response_text = generate_response(user_text, context)

        return response_text, intent, rag_context

    def process_text(self, user_text: str):
        """Process pre-transcribed text (used by /chat and testing)."""
        response_text, intent, _ = self._route_intent(user_text)
        audio_url = text_to_speech(response_text)

        return {
            "user_text": user_text,
            "response_text": response_text,
            "audio_url": audio_url,
            "intent": intent,
        }

    def process_audio(self, audio_bytes):
        user_text = transcribe_audio(audio_bytes)
        response_text, intent, _ = self._route_intent(user_text)
        audio_url = text_to_speech(response_text)

        return {
            "user_text": user_text,
            "response_text": response_text,
            "audio_url": audio_url,
            "intent": intent,
        }

    def chat(self, text: str):
        response_text, _, _ = self._route_intent(text)
        return response_text
