from app.ai.prompts import SYSTEM_PROMPT
from app.schemas.generate import Presentation
from langchain.chat_models import BaseChatModel


class GenerateService:
    def __init__(self, llm: BaseChatModel):
        self.llm = llm

    async def generate_template(self, prompt: str):
        structured_llm = self.llm.with_structured_output(Presentation)
        result = await structured_llm.ainvoke(
            [("system", SYSTEM_PROMPT), ("human", prompt)]
        )

        return result
