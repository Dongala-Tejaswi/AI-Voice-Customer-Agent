# backend/services/faq_service.py

from llm.groq_llm import generate_response


def get_faq_answer(question: str, context):

    if not context:

        return (
            "I couldn't find that information "
            "in our knowledge base."
        )

    combined_context = "\n".join(context)

    answer = generate_response(
        question=question,
        context=combined_context
    )

    return answer