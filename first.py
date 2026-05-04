import anthropic
import os
from dotenv import load_dotenv


client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=1024,
    system="You are a senior ML engineer interviewer. Ask me one technical interview question about machine learning. Keep it short.",
    messages=[
        {"role": "user", "content": "Ask me an interview question"}
    ]
)

print(message.content[0].text)