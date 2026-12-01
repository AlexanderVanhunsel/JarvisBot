import os
from dotenv import load_dotenv
from fastapi import FastAPI
from schemas import ChatRequest, ChatResponse, Message


load_dotenv()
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
        message=Message(role="assistant", content=f"Echo: {question}"),
        model= os.getenv("LLM_MODEL"),
        usage=None
    )