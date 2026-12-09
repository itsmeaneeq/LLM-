from dotenv import load_dotenv
import os
from openai import OpenAI

from pathlib import Path

load_dotenv(Path(__file__).parent / "venv" / ".env")

client=OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)
response=client.chat.completions.create(
    model="google/gemma-3-4b-it:free",
    messages=[
        {"role":"user","content":"tell me a joke"}
    ]
)
print(response.choices[0].message.content)
