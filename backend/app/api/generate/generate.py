from typing import Annotated

from app.api.generate.depends import get_generate_service
from app.schemas.generate import GeneratePayload
from app.services.generate_template import GenerateService
from fastapi import APIRouter, Depends

generate_router = APIRouter()


@generate_router.post("/")
async def generate(
    payload: GeneratePayload,
    generate_service: Annotated[GenerateService, Depends(get_generate_service)],
):
    result = await generate_service.generate_template(payload.prompt)
    return result
