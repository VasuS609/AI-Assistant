import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv();

client = OpenAI(
    base_url = os.getenv("BASE_URL"),
    api_key = os.getenv("API_KEY")
)

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "break"]:
        break;

    response = client.chat.completions.create(
        model = os.getenv("MODEL", "gpt-4o-mini"),
        messages = [{
            "role":"user",
            "content": user_input
        }]
    )


print("Assistance: ", response.choices[0].messages.content)


