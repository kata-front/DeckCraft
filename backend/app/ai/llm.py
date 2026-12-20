from functools import cache

from app.config import settings
from langchain.chat_models import init_chat_model


@cache
def get_llm():
    return init_chat_model(
        model=settings.chat_model,
        api_key=settings.gemini_api_key,
        model_provider=settings.chat_model_provider,
        timeout=20,
    )
