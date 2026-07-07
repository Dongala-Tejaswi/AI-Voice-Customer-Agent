# backend/api/vapi.py

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from config.settings import settings
from telephony.vapi_client import VapiClient
from telephony.twilio_sip import setup_twilio_sip_trunk

router = APIRouter()
vapi = VapiClient()


class SetupTwilioRequest(BaseModel):
    sip_domain: str | None = Field(None, description="Twilio SIP domain (e.g. your-trunk.pstn.twilio.com)")
    sip_username: str | None = Field(None, description="Twilio SIP username")
    sip_password: str | None = Field(None, description="Twilio SIP password")
    phone_number: str | None = Field(None, description="Twilio Indian phone number (e.g. +919876543210)")
    name: str = Field("Twilio India Trunk", description="Name for the SIP trunk")


class OutboundCallRequest(BaseModel):
    phone_number: str = Field(
        ...,
        description="E.164 format, e.g. +919876543210 for India or +14155552671 for US",
        examples=["+919876543210"],
    )
    assistant_id: str | None = None


class SetupAssistantRequest(BaseModel):
    server_url: str | None = Field(
        None,
        description="Public URL for webhooks (defaults to PUBLIC_SERVER_URL)",
    )


@router.get("/status")
def vapi_status():
    return {
        "configured": bool(settings.VAPI_API_KEY),
        "assistant_id": settings.VAPI_ASSISTANT_ID or None,
        "public_server_url": settings.PUBLIC_SERVER_URL or None,
        "webhook_path": "/vapi/webhook",
    }


@router.post("/setup-assistant")
def setup_assistant(req: SetupAssistantRequest | None = None):
    server_url = (req.server_url if req else None) or settings.PUBLIC_SERVER_URL

    if settings.VAPI_ASSISTANT_ID:
        assistant = vapi.update_assistant(
            settings.VAPI_ASSISTANT_ID,
            server_url=server_url,
        )
        action = "updated"
    else:
        assistant = vapi.create_assistant(server_url=server_url)
        action = "created"

    return {
        "action": action,
        "assistant_id": assistant.get("id"),
        "message": (
            "Assistant provisioned. Save the assistant_id as "
            "VAPI_ASSISTANT_ID in your .env file."
        ),
        "assistant": assistant,
    }


@router.post("/calls")
def create_outbound_call(req: OutboundCallRequest):
    call = vapi.create_outbound_call(
        phone_number=req.phone_number,
        assistant_id=req.assistant_id,
    )
    return {"message": "Outbound call initiated", "call": call}


@router.get("/calls/{call_id}")
def get_call(call_id: str):
    return vapi.get_call(call_id)


@router.delete("/calls/{call_id}")
def end_call(call_id: str):
    return vapi.end_call(call_id)


@router.post("/setup-twilio")
def setup_twilio(req: SetupTwilioRequest | None = None):
    """
    Register a Twilio SIP trunk and Indian phone number with Vapi.

    Use this to enable calls to/from Indian numbers (+91).
    Requires a Twilio Elastic SIP Trunk configured to route to Vapi.
    """
    result = setup_twilio_sip_trunk(
        sip_domain=req.sip_domain if req else None,
        sip_username=req.sip_username if req else None,
        sip_password=req.sip_password if req else None,
        phone_number=req.phone_number if req else None,
        name=req.name if req else "Twilio India Trunk",
    )
    return result


@router.get("/phone-numbers")
def list_phone_numbers():
    if not settings.VAPI_API_KEY:
        raise HTTPException(status_code=500, detail="VAPI_API_KEY is not configured")
    return vapi.list_phone_numbers()
