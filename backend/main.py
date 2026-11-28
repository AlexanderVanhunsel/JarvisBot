import os
from fastapi import FastAPI
from schemas import ChatRequest, ChatResponse, Message



app = FastAPI()

#ENDPOINT: GET /health
@app.get("/health")
def get_status():
    return {"status": "ok"}

#ENDPOINT: POST /chat
@app.post("/chat")
def chat(request: ChatRequest) -> ChatResponse:
    question = request.messages[-1].content

    return ChatResponse(
        message=Message(role="assistent", content=f"Echo: {question}"),
        model= os.getenv("LLM_MODEL"),
        usage=None
    )