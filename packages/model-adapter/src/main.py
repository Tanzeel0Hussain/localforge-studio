from fastapi import FastAPI, HTTPException
from src.ollama_client import ChatRequest, ChatResponse, generate_local_response

app = FastAPI(title="LocalForge Model Adapter", version="0.1.0")

@app.get("/health")
async def health():
    return {"status": "ok", "backend": "ollama", "default_model": "deepseek-r1:14b"}

@app.post("/v1/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    try:
        return await generate_local_response(req)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
