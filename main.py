from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import requests
import uvicorn

app = FastAPI()

class ChatRequest(BaseModel):
    message: str
    model: str = "phi3:mini"

@app.post("/chat")
async def chat(request: ChatRequest):
    ollama_url = "http://localhost:11434/api/generate"
    payload = {
        "model": request.model,
        "prompt": request.message,
        "stream": False
    }
    try:
        response = requests.post(ollama_url, json=payload)
        response.raise_for_status()
        result = response.json()
        return {"response": result.get("response", "")}
    except requests.exceptions.RequestException as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)