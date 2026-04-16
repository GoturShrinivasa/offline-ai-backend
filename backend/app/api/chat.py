from fastapi import APIRouter

router = APIRouter(prefix="/chat")

@router.post("/")
async def chat(message: dict):
    user_msg = message.get("message")

    return {
        "reply": f"You said: {user_msg}"
    }