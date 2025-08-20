import asyncio
import uuid
from fastapi import FastAPI, Body
from fastapi.middleware.cors import CORSMiddleware
from scrape import scrape_web  # your Zendriver scraping function
from anthropic_helper import ask_anthropic

app = FastAPI(title="AI Web Scraper")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/scrape_ai")
async def scrape_ai(payload: dict = Body(...)):
    url = payload.get("url")
    prompt = payload.get("prompt", "")
    session_id = str(uuid.uuid4())

    if not url:
        return {"error": "URL is required", "results": [], "text": "", "session_id": session_id}

    try:
        html = await scrape_web(url)
        ai_text = await asyncio.to_thread(ask_anthropic, prompt, html)
        return {"error": None, "results": [html], "text": ai_text, "session_id": session_id}
    except Exception as e:
        return {"error": str(e), "results": [], "text": "", "session_id": session_id}
