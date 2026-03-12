from fastapi import APIRouter, Depends

from app.core.security import get_current_user
from app.integrations.chatbot import answer_question
from app.schemas.api import ChatbotOut, ChatbotQueryIn

router = APIRouter(prefix="/chatbot", tags=["chatbot"])


@router.post("/query", response_model=ChatbotOut)
async def query_chatbot(payload: ChatbotQueryIn, current=Depends(get_current_user)):
    answer = await answer_question(payload.question)
    return ChatbotOut(answer=answer)
