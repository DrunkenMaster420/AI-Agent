# gpt.py
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables (optional here if already loaded in main)
load_dotenv()

api_token = os.getenv("OPENROUTER_API_KEY")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_token,
)

def get_gpt_response(prompt: str, model: str = "mistralai/mixtral-8x7b-instruct") -> str:
    response = client.chat.completions.create(
        extra_body={},
        model=model,
        messages=[
            {"role": "user", "content": prompt}
        ]
    )
    return response.choices[0].message.content


