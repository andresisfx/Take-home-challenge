from fastapi import FastAPI

app = FastAPI()


@app.get("/health")
def check():
    return {"status": "ok"}

