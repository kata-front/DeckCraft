from app.api.generate.generate import generate_router
from dotenv import load_dotenv
from fastapi import FastAPI

load_dotenv()

app = FastAPI()

app.include_router(generate_router, prefix="/generate")


@app.get("/health")
async def health():
    return {"status": "ok"}
