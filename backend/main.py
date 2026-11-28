
from fastapi import FastAPI

app = FastAPI()

#ENDPOINT: GET /health
@app.get("/health")
def get_status():
    return {"status": "ok"}