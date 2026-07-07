from groq import Groq

from config.settings import settings
from llm.prompt import SYSTEM_PROMPT, RAG_PROMPT

client = Groq(api_key=settings.GROQ_API_KEY)
MODEL_NAME = settings.GROQ_MODEL


def generate_response(question: str, context: str = "") -> str:
    """
    Generate an AI response using Groq.

    Args:
        question: Customer's question
        context: Retrieved RAG context

    Returns:
        AI generated response
    """

    try:

        if context:

            user_prompt = RAG_PROMPT.format(
                context=context,
                question=question
            )

        else:

            user_prompt = question

        completion = client.chat.completions.create(

            model=MODEL_NAME,

            temperature=0.3,

            max_tokens=512,

            messages=[

                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },

                {
                    "role": "user",
                    "content": user_prompt
                }

            ]
        )

        answer = completion.choices[0].message.content

        return answer.strip()

    except Exception as e:

        print("Groq Error:", e)

        return (
            "I'm sorry. I'm having trouble generating "
            "a response at the moment."
        )


def chat(question: str):

    """
    Simple chat without RAG.
    """

    return generate_response(question, "")


if __name__ == "__main__":

    while True:

        q = input("You : ")

        if q.lower() == "exit":
            break

        reply = chat(q)

        print("AI :", reply)