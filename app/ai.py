import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def ask_ai(question):
    response = client.responses.create(
        model="openrouter/free" ,
        input=question
    )

    return response.output_text


if __name__ == "__main__":
    answer = ask_ai("What is Docker?")
    print(answer)   

def answer_from_context(question, context):
    prompt = f"""
You are an AI documentation assistant.

Answer the user's question using ONLY the documentation provided below.

If the answer cannot be found in the documentation, say:
"I could not find the answer in the provided documentation."

Documentation:
{context}

Question:
{question}
"""

    response = client.responses.create(
        model="openrouter/free",
        input=prompt
    )

    return response.output_text

if __name__ == "__main__":

    context = """
    Docker containers are lightweight environments used to run applications.
    Docker images are templates used to create containers.
    """

    question = "What are Docker containers?"

    answer = answer_from_context(question, context)

    print("\nAnswer:")
    print(answer)