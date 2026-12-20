from typing import Annotated

from app.ai.llm import get_llm
from app.services.generate_template import GenerateService
from fastapi import Depends
from langchain.chat_models import BaseChatModel


def get_generate_service(llm: Annotated[BaseChatModel, Depends(get_llm)]):
    return GenerateService(llm)
