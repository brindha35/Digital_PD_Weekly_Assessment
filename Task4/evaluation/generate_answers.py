
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "qwen2.5:3b"


def generate_answer(question, context):
    prompt = f"""
You are an enterprise HR policy assistant.

Answer the question using ONLY the information in the context.

Instructions:
1. Read the entire context carefully.
2. If the context contains information that answers the question,
   provide a clear and direct answer.
3. Understand equivalent meanings. For example:
   - "manager approval" means approval is required.
   - "employees can access only their own information"
     means they cannot access another employee's information.
4. Do not answer "I don't know" when the context contains the answer.
5. If the answer is genuinely unavailable in the context,
   respond exactly: I don't know.
6. Never invent policy details.

Context:
{context}

Question:
{question}

Answer:
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0}
        },
        timeout=120
    )

    response.raise_for_status()
    return response.json()["response"].strip()


if __name__ == "__main__":
    context = """
    Employees can request work from home with manager approval.
    Employees can access only their own personal employment information.
    """

    questions = [
        "Can employees work from home without approval?",
        "Can employees access another employee's personal employment information?"
    ]

    for question in questions:
        print("\nQuestion:", question)
        print("Answer:", generate_answer(question, context))

