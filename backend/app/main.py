from fastapi import FastAPI
from app.api import chat

app = FastAPI()

@app.get("/")
def root():
    return {"message": "API is running"}

app.include_router(chat.router)