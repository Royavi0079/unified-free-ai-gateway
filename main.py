import os
import litellm
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from litellm import completion

litellm.drop_params = True

app = FastAPI(title="Unified Free AI API Gateway")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MASTER_KEY = os.getenv("MASTER_API_KEY", "default-secret-key")

FALLBACK_MODELS = [
    "gemini/gemini-3.5-flash-lite",
    "groq/llama-3.3-70b-versatile",
    "openrouter/meta-llama/llama-3.3-70b-instruct:free"
]

class Message(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    model: Optional[str] = "auto-free"
    messages: List[Message]
    temperature: Optional[float] = 0.7

@app.get("/")
def home():
    return {"status": "online", "message": "Unified Free AI Gateway is running!"}

@app.post("/v1/chat/completions")
async def chat_completions(request: ChatRequest, authorization: Optional[str] = Header(None)):
    if not authorization or authorization.replace("Bearer ", "") != MASTER_KEY:
        raise HTTPException(status_code=401, detail="Invalid Master API Key")

    messages_dict = [msg.model_dump() for msg in request.messages]
    errors = []

    for model_name in FALLBACK_MODELS:
        try:
            response = completion(
                model=model_name,
                messages=messages_dict,
                temperature=request.temperature
            )
            return response
        except Exception as e:
            errors.append(f"{model_name} failed: {str(e)}")
            continue

    raise HTTPException(status_code=503, detail={"message": "All free tiers exhausted", "errors": errors})
    
