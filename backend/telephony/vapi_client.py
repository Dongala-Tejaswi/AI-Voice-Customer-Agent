# backend/telephony/vapi_client.py

import requests
from fastapi import HTTPException

from config.settings import settings
from llm.prompt import SYSTEM_PROMPT
from telephony.phone_utils import is_india_number, normalize_phone_number

VAPI_BASE_URL = "https://api.vapi.ai"


class VapiClient:

    def __init__(self):
        self.api_key = settings.VAPI_API_KEY
        self.headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

    def _request(self, method: str, path: str, **kwargs):
        if not self.api_key:
            raise HTTPException(
                status_code=500,
                detail="VAPI_API_KEY is not configured",
            )

        response = requests.request(
            method,
            f"{VAPI_BASE_URL}{path}",
            headers=self.headers,
            timeout=30,
            **kwargs,
        )

        if not response.ok:
            raise HTTPException(
                status_code=response.status_code,
                detail=response.text,
            )

        return response.json() if response.content else {}

    def _build_voice_config(self) -> dict:
        provider = settings.VAPI_VOICE_PROVIDER.lower()
        if provider == "11labs":
            return {
                "provider": "11labs",
                "voiceId": settings.ELEVENLABS_VOICE_ID,
            }
        return {
            "provider": "vapi",
            "voiceId": settings.VAPI_VOICE_ID,
        }

    def build_assistant_payload(self, server_url: str) -> dict:
        webhook_url = f"{server_url.rstrip('/')}/vapi/webhook"

        return {
            "name": "AI Customer Support Agent",
            "firstMessage": (
                "Hello! Welcome to customer support. "
                "How can I help you today?"
            ),
            "model": {
                "provider": "groq",
                "model": settings.GROQ_MODEL,
                "temperature": 0.3,
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                ],
                "tools": [
                    {
                        "type": "function",
                        "function": {
                            "name": "check_order_status",
                            "description": (
                                "Look up the status of a customer order. "
                                "Use when the caller asks about order tracking "
                                "or delivery status."
                            ),
                            "parameters": {
                                "type": "object",
                                "properties": {
                                    "user_query": {
                                        "type": "string",
                                        "description": (
                                            "The caller's full question, "
                                            "including the order number if given"
                                        ),
                                    },
                                },
                                "required": ["user_query"],
                            },
                        },
                    },
                    {
                        "type": "function",
                        "function": {
                            "name": "book_appointment",
                            "description": (
                                "Book a support appointment for the caller"
                            ),
                            "parameters": {
                                "type": "object",
                                "properties": {
                                    "user_query": {
                                        "type": "string",
                                        "description": (
                                            "The caller's appointment request"
                                        ),
                                    },
                                },
                                "required": ["user_query"],
                            },
                        },
                    },
                    {
                        "type": "function",
                        "function": {
                            "name": "transfer_to_human",
                            "description": (
                                "Transfer the caller to a human agent for "
                                "complex issues, complaints, or escalation"
                            ),
                            "parameters": {
                                "type": "object",
                                "properties": {
                                    "reason": {
                                        "type": "string",
                                        "description": "Why escalation is needed",
                                    },
                                },
                                "required": ["reason"],
                            },
                        },
                    },
                ],
            },
            "voice": self._build_voice_config(),
            "transcriber": {
                "provider": "deepgram",
                "model": "nova-2",
                "language": "en",
            },
            "server": {
                "url": webhook_url,
            },
            "serverMessages": [
                "tool-calls",
                "status-update",
                "end-of-call-report",
                "transcript",
            ],
        }

    def create_assistant(self, server_url: str | None = None) -> dict:
        url = server_url or settings.PUBLIC_SERVER_URL
        if not url:
            raise HTTPException(
                status_code=400,
                detail=(
                    "Set PUBLIC_SERVER_URL in .env to your public URL "
                    "(e.g. ngrok) before creating an assistant"
                ),
            )

        payload = self.build_assistant_payload(url)
        return self._request("POST", "/assistant", json=payload)

    def update_assistant(
        self, assistant_id: str, server_url: str | None = None
    ) -> dict:
        url = server_url or settings.PUBLIC_SERVER_URL
        if not url:
            raise HTTPException(
                status_code=400,
                detail="PUBLIC_SERVER_URL is required to update assistant",
            )

        payload = self.build_assistant_payload(url)
        return self._request(
            "PATCH", f"/assistant/{assistant_id}", json=payload
        )

    def get_assistant(self, assistant_id: str) -> dict:
        return self._request("GET", f"/assistant/{assistant_id}")

    def create_sip_trunk_credential(
        self,
        name: str,
        gateway_ip: str,
        auth_username: str,
        auth_password: str,
    ) -> dict:
        payload = {
            "provider": "byo-sip-trunk",
            "name": name,
            "gateways": [
                {
                    "ip": gateway_ip,
                    "inboundEnabled": False,
                    "outboundEnabled": True,
                }
            ],
            "outboundLeadingPlusEnabled": True,
            "outboundAuthenticationPlan": {
                "authUsername": auth_username,
                "authPassword": auth_password,
            },
        }
        return self._request("POST", "/credential", json=payload)

    def register_byo_phone_number(
        self,
        number: str,
        credential_id: str,
        name: str,
    ) -> dict:
        payload = {
            "provider": "byo-phone-number",
            "name": name,
            "number": number,
            "numberE164CheckEnabled": False,
            "credentialId": credential_id,
        }
        return self._request("POST", "/phone-number", json=payload)

    def create_outbound_call(
        self,
        phone_number: str,
        assistant_id: str | None = None,
        phone_number_id: str | None = None,
    ) -> dict:
        aid = assistant_id or settings.VAPI_ASSISTANT_ID
        if not aid:
            raise HTTPException(
                status_code=400,
                detail=(
                    "VAPI_ASSISTANT_ID is not set. "
                    "Run POST /api/vapi/setup-assistant first."
                ),
            )

        pid = phone_number_id or settings.VAPI_PHONE_NUMBER_ID
        normalized = normalize_phone_number(phone_number)
        india = is_india_number(normalized)

        if india and not pid:
            raise HTTPException(
                status_code=400,
                detail=(
                    "India calls require a SIP-connected phone number. "
                    "Set VAPI_PHONE_NUMBER_ID in .env or run "
                    "POST /api/vapi/setup-twilio first."
                ),
            )

        customer = {"number": normalized}
        if india:
            customer["numberE164CheckEnabled"] = False

        payload = {
            "assistantId": aid,
            "customer": customer,
        }

        if pid:
            payload["phoneNumberId"] = pid
            return self._request("POST", "/call/phone", json=payload)

        return self._request("POST", "/call", json=payload)

    def get_call(self, call_id: str) -> dict:
        return self._request("GET", f"/call/{call_id}")

    def end_call(self, call_id: str) -> dict:
        return self._request("DELETE", f"/call/{call_id}")

    def list_phone_numbers(self) -> list:
        return self._request("GET", "/phone-number")
