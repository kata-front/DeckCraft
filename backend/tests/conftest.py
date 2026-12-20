from unittest.mock import AsyncMock, MagicMock

import pytest
from app.main import app
from app.schemas.generate import Presentation
from httpx import ASGITransport, AsyncClient


@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client


@pytest.fixture
def slides():
    return [
        {"background": "FFFFFF", "elements": [], "notes": None},
        {"background": "FFFFFF", "elements": [], "notes": None},
    ]


@pytest.fixture
def fake_llm(slides):
    structured_llm = MagicMock()
    structured_llm.ainvoke = AsyncMock(
        return_value=Presentation(slides=slides, title="Test Presentation")
    )

    llm = MagicMock()
    llm.with_structured_output = MagicMock(return_value=structured_llm)

    return llm
