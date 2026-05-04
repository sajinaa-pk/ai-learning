import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def extract_filters(user_query):
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=500,
        temperature=0,
        system="""You are a product search assistant. 
Extract search filters from the user's query and return ONLY a JSON object.
No explanation, no extra text — just JSON.

Format:
{
    "category": "string or null",
    "max_price": number or null,
    "min_price": number or null,
    "keyword": "string or null"
}""",
        messages=[
            {"role": "user", "content": user_query}
        ]
    )
    raw = message.content[0].text
    cleaned = raw.replace("```json", "").replace("```", "").strip()
    return cleaned

queries = [
    "cheap laptops under 30000",
    "red running shoes",
    "gaming mouse between 1000 and 3000 rupees",
    "wireless headphones"
]

print("=" * 50)
print("AI PRODUCT SEARCH — Filter Extraction")
print("=" * 50)
print()

for query in queries:
    print(f"User typed  : {query}")
    result = extract_filters(query)
    print(f"Raw Claude response: '{result}'")
    parsed = json.loads(result)
    print(f"Claude extracted: {json.dumps(parsed, indent=2)}")
    print("-" * 40)