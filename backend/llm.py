

import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY was not found in .env")

client = Groq(api_key=api_key)


def generate_response(question, context):

    prompt = f"""
    You are an educational assistant.

    Answer the user's question using ONLY the
    information provided in the context.

    If the answer is not available in the context,
    say: "I could not find the answer in the PDF."

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        max_completion_tokens=500
    )

    return response.choices[0].message.content
