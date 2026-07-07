def detect_intent(text):

    text = text.lower()

    if "order" in text:
        return "order"

    if "appointment" in text or "book" in text:
        return "appointment"

    if "refund" in text or "policy" in text:
        return "faq"

    return "general"