# backend/telephony/phone_utils.py

import re


def normalize_phone_number(number: str) -> str:
    """
    Normalize a phone number to E.164 format.

    Examples:
        +919876543210  ->  +919876543210
        919876543210   ->  +919876543210
        9876543210     ->  +919876543210  (assumes India if 10 digits)
        +14155552671   ->  +14155552671
    """
    cleaned = re.sub(r"[\s\-\(\)]", "", number.strip())

    if not cleaned.startswith("+"):
        if len(cleaned) == 10:
            # Assume Indian number
            cleaned = "+91" + cleaned
        elif cleaned.startswith("91") and len(cleaned) == 12:
            cleaned = "+" + cleaned
        else:
            cleaned = "+" + cleaned

    return cleaned


def is_india_number(number: str) -> bool:
    """Check if the phone number is an Indian number (+91)."""
    normalized = normalize_phone_number(number)
    return normalized.startswith("+91")
