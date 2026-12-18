from random import choice
import uvicorn
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class Joke(BaseModel):
    setup: str
    punchline: str
    tag: str

jokes: list[dict] = [
    {"setup": "Why did the scarecrow win an award?", "punchline": "Because he was outstanding in his field!", "tag": "pun"},
    {"setup": "Why don't scientists trust atoms?", "punchline": "Because they make up everything!", "tag": "science"},
    {"setup": "Why did the bicycle fall over?", "punchline": "Because it was two-tired!", "tag": "pun"}
]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/")
def read_root() -> dict:
    return {"message": "Welcome to the Joke API!"}

@app.get("/joke")
def get_joke(tag: str | None = None) -> dict:
    if tag is not None:
        filtered: list[dict] = [i for j in jokes if j["tag"] = tag]
        if not filtered:
            raise HTTPException(status_code=404, detail=f"No jokes found for the tag: {tag}")
        return choice(filtered)
    return choice(jokes)

@app.post("/webhook")
def webhook(data: dict):
    print(data)
    return {"recibido": True}