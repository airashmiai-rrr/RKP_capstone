import sys
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client=OpenAI()

def ask(question: str) -> str:
    """send one question to the LLM and return the answer text."""
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "you are concise"},
            {"role": "user", "content": question},
        ],
        temperature=1,
    )
    return resp.choices[0].message.content

if __name__ == "__main__":
    q = " ".join(sys.argv[1:]) or "Say hello in one sentence."
    print(ask(q))