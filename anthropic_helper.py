import os
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))

def ask_anthropic(prompt: str, html_snippet: str):
    response = client.messages.create(
        model="claude-opus-4-20250514",  # Use the correct model ID
        system="You are an AI scraping assistant. Analyze website HTML and answer user questions.",
        messages=[
            {
                "role": "user",
                "content": f"Here is the scraped HTML:\n{html_snippet}\n\nNow, {prompt}"
            }
        ],
        max_tokens=500
    )

    # Extract AI's text response
    return response.completion if hasattr(response, "completion") else response.content[0].text
