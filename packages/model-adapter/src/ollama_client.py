import re
import httpx
from pydantic import BaseModel

OLLAMA_BASE_URL = "http://localhost:11434"
DEFAULT_MODEL = "deepseek-r1:14b"

class ChatRequest(BaseModel):
    prompt: str
    model: str = DEFAULT_MODEL
    system: str = "You are LocalForge Studio's senior coding and security audit agent."

class ChatResponse(BaseModel):
    model: str
    thinking: str
    answer: str

def parse_deepseek_output(raw_text: str) -> tuple[str, str]:
    think_match = re.search(r"<think>(.*?)</think>", raw_text, flags=re.DOTALL)
    thinking = think_match.group(1).strip() if think_match else ""
    answer = re.sub(r"<think>.*?</think>", "", raw_text, flags=re.DOTALL).strip()
    return thinking, answer

async def generate_local_response(req: ChatRequest) -> ChatResponse:
    payload = {
        "model": req.model,
        "prompt": req.prompt,
        "system": req.system,
        "stream": False
    }
    async with httpx.AsyncClient(timeout=120.0) as client:
        res = await client.post(f"{OLLAMA_BASE_URL}/api/generate", json=payload)
        res.raise_for_status()
        data = res.json()

    thinking, answer = parse_deepseek_output(data.get("response", ""))
    return ChatResponse(model=req.model, thinking=thinking, answer=answer)
