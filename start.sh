#!/usr/bin/env bash
set -e

# Start llama.cpp server in background on localhost:8000
/opt/llama.cpp/server -m /models/tinyllama.gguf -c 2048 -ngl 0 --host 127.0.0.1 --port 8000 > /app/llama.log 2>&1 &
LLAMA_PID=$!
echo "llama.cpp server started (pid $LLAMA_PID) on http://127.0.0.1:8000"

# Start FastAPI app
echo "Starting FastAPI on 0.0.0.0:${PORT} ..."
exec python3 -m uvicorn app:app --host 0.0.0.0 --port ${PORT}
