import os

from dotenv import load_dotenv
from groq import Groq
load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY is not set")

client = Groq(api_key=GROQ_API_KEY)

def generate_answer(question, context):
    prompt = f"""
You are DoubtAI, a helpful educational assistant.

Answer the student's question using only the provided context.
If the answer is not available in the context, say that you don't have enough information.

Context:
{context}

Question:
{question}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content