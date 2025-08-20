from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
import requests
import os

# llama.cpp server endpoint (internal)
LLAMA_URL = os.environ.get("LLAMA_URL", "http://127.0.0.1:8000/v1/chat/completions")

app = FastAPI(title="Fake DearOne Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

SYSTEM_PROMPT = (
    "You are a helpful, immersive roleplay assistant. "
    "Stay in character, write vivid but concise replies, and continue the scene."
)

@app.get("/")
def root():
    return {"ok": True, "message": "Fake DearOne Backend ready", "endpoints": ["/api/chat"]}

@app.post("/api/chat")
async def chat(request: Request):
    data = await request.json()
    user_message = (data.get("message") or "").strip()
    char_prompt = data.get("character", "")
    system_prompt = data.get("system", SYSTEM_PROMPT)
    max_tokens = int(data.get("max_tokens", 200))
    temperature = float(data.get("temperature", 0.9))

    if not user_message:
        return {"reply": ""}

    if char_prompt:
        system_prompt = system_prompt + "\nCharacter Setup: " + char_prompt

    payload = {
        "model": "local-llama",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_message},
        ],
        "temperature": temperature,
        "max_tokens": max_tokens,
        "stream": False,
    }

    r = requests.post(LLAMA_URL, json=payload, timeout=120)
    r.raise_for_status()
    out = r.json()
    reply = out.get("choices", [{}])[0].get("message", {}).get("content", "...")
    return {"reply": reply}
