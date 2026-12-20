import pytest
from app.api.generate.depends import get_llm
from app.main import app


async def test_health(client):
    resp = await client.get("/health")
    assert resp.status_code == 200
    assert resp.json() == {"status": "ok"}


@pytest.mark.parametrize(
    "prompt",
    [
        "Создай презентацию про бизнес с двумя слайдами",
        "Создай презентацию про IT с тремя слайдами",
    ],
)
async def test_generate(client, fake_llm, prompt):
    app.dependency_overrides[get_llm] = lambda: fake_llm

    resp = await client.post("/generate/", json={"prompt": prompt})

    assert resp.status_code == 200

    data = resp.json()
    assert "slides" in data
    assert len(data["slides"]) > 0
