import os
import httpx
from fastapi import FastAPI
from pydantic import BaseModel

DATABASE_URI = os.getenv("DATABASE_URL")
OLLAMA = os.getenv("OLLAMA_URL")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL")

app = FastAPI()


class ChatRequest(BaseModel):
	prompt: str


@app.post("/chat")
async def chat(body: ChatRequest):
	async with httpx.AsyncClient() as client:
		payload = {
			"model": OLLAMA_MODEL,
			"prompt": body.prompt,
			"stream": False
		}
		res = await client.post(f"{OLLAMA}/api/generate", json=payload)
		output = res.json().get("response")
	
	return {"response": output}
