#!/bin/sh
set -e

MODEL=${OLLAMA_MODEL:-llama3}

/bin/ollama serve & SERVER_PID=$!

echo "Waiting for Ollama to start..."
until ollama list >/dev/null 2>&1; do
  sleep 1
done
echo "Ollama is ready!"

echo "Pulling $MODEL..."
ollama pull "$MODEL"

echo "Warming $MODEL with simple prompt"
ollama run "$MODEL" "Hello"

echo "$MODEL is ready."
touch /ready

wait "$SERVER_PID"
