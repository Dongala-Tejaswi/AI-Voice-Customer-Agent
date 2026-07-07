# backend/telephony/twilio_sip.py

from config.settings import settings
from telephony.phone_utils import normalize_phone_number
from telephony.vapi_client import VapiClient


def setup_twilio_sip_trunk(
    sip_domain: str | None = None,
    sip_username: str | None = None,
    sip_password: str | None = None,
    phone_number: str | None = None,
    name: str = "Twilio India Trunk",
) -> dict:
    """
    Register a Twilio SIP trunk and Indian phone number with Vapi.

    Requires Twilio Elastic SIP Trunk configured to route to Vapi.
    See: https://docs.vapi.ai/advanced/sip/sip-trunk
    """
    domain = sip_domain or settings.TWILIO_SIP_DOMAIN
    username = sip_username or settings.TWILIO_SIP_USERNAME
    password = sip_password or settings.TWILIO_SIP_PASSWORD
    number = phone_number or settings.TWILIO_PHONE_NUMBER

    if not all([domain, username, password, number]):
        raise ValueError(
            "Twilio SIP setup requires TWILIO_SIP_DOMAIN, "
            "TWILIO_SIP_USERNAME, TWILIO_SIP_PASSWORD, and TWILIO_PHONE_NUMBER"
        )

    client = VapiClient()
    credential = client.create_sip_trunk_credential(
        name=name,
        gateway_ip=domain,
        auth_username=username,
        auth_password=password,
    )

    normalized = normalize_phone_number(number)
    phone = client.register_byo_phone_number(
        number=normalized,
        credential_id=credential["id"],
        name=f"Twilio {normalized}",
    )

    return {
        "credential_id": credential["id"],
        "phone_number_id": phone["id"],
        "phone_number": normalized,
        "message": (
            "Twilio SIP trunk registered. Save phone_number_id as "
            "VAPI_PHONE_NUMBER_ID in your .env file."
        ),
    }
