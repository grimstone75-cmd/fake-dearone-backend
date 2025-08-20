# 🔌 Fake DearOne Backend — One‑Click Railway Deploy

A plug‑and‑play **DearOne‑style RP backend** you can deploy with one click on Railway.
It serves `POST /api/chat` and proxies to a tiny, free model via `llama.cpp` inside the same container.

## ✨ Features
- **No keys. No paywall.** Unlimited messages (your server, your rules).
- **Single container** that runs both:
  - `llama.cpp` server on `localhost:8000`
  - `FastAPI` gateway on `$PORT` (Railway’s assigned port)
- **Tiny model**: TinyLlama‑1.1B‑Chat Q4_K_M (fast; upgradeable).

## 🚀 One‑Click Deploy on Railway
1. Create a **public GitHub repo** with these files (Upload from ZIP is fine).
2. Click this (after pushing the repo):  
   **https://railway.app/new/template?template=GITHUB_URL_OF_YOUR_REPO**
   - Replace `GITHUB_URL_OF_YOUR_REPO` with your repo URL (e.g., `https://github.com/username/fake-dearone-backend-railway`).
3. Railway builds and deploys automatically.
4. Grab the **public URL** (something like `https://your-app.up.railway.app`).
5. Use in your client:
   - **Base:** `https://your-app.up.railway.app`
   - **Endpoint:** `/api/chat`
   - **JSON:** `{ "message": "Hello there" }` → `{ "reply": "..." }`

## 🧪 Test
```bash
curl -X POST https://your-app.up.railway.app/api/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"Greet me like a tavern keeper."}'
```

## ⚙️ Customize (Optional)
- Swap model: edit Dockerfile URL to a different **GGUF** (e.g., a 7B/13B chat model) — needs more RAM/CPU or GPU host.
- Tune behavior: edit `SYSTEM_PROMPT` in `app.py`.
- Client hints: send `"character": "Name: ... Personality: ..."`, `"temperature": 0.7-1.1"`, `"max_tokens": 200-512"`.

## 📄 Endpoints
- `GET /` → health/info
- `POST /api/chat` → `{ "message": "...", "character": "...", "temperature": 0.9, "max_tokens": 200 }`

## 📝 Notes
- Railway free tier resources vary; this uses a **tiny model** for speed and cost‑friendliness.
- For bigger models, consider a GPU host (RunPod/Vast) and update the Dockerfile to download a larger GGUF.
