from fastapi import FastAPI

from src.presentation.routers.items import router

app = FastAPI()

app.include_router(router, prefix="/items", tags=["items"])


@app.get("/health")
def check():
    return {"status": "ok"}

