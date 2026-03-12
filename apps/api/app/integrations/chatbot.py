from app.core.config import get_settings


async def answer_question(question: str) -> str:
    settings = get_settings()
    if settings.chatbot_provider == "mock":
        return f"I can help with verification, OTP, and rental filters. You asked: {question}"

    return "Chatbot provider configured but not implemented in this starter."
