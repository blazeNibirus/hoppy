from datetime import datetime

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="HOPPY API",
    version="0.1.0"
)


class CompleteQuest(BaseModel):
    quest_id: int


user = {
    "name": "Player",
    "level": 1,
    "xp": 0,
    "coins": 0,
    "streak": 0,
    "jumps": 0
}

quests = [
    {
        "id": 1,
        "title": "Drink water",
        "xp": 20,
        "coins": 5
    },
    {
        "id": 2,
        "title": "Walk 15 minutes",
        "xp": 40,
        "coins": 10
    },
    {
        "id": 3,
        "title": "Read 10 minutes",
        "xp": 35,
        "coins": 8
    }
]


@app.get("/")
def root():
    return {
        "app": "HOPPY",
        "status": "running",
        "time": datetime.now()
    }


@app.get("/me")
def me():
    return user


@app.get("/quests")
def get_quests():
    return quests


@app.post("/complete")
def complete(data: CompleteQuest):
    quest = next((q for q in quests if q["id"] == data.quest_id), None)

    if quest is None:
        raise HTTPException(status_code=404, detail="Quest not found")

    user["xp"] += quest["xp"]
    user["coins"] += quest["coins"]
    user["jumps"] += 1

    while user["xp"] >= user["level"] * 100:
        user["xp"] -= user["level"] * 100
        user["level"] += 1

    return {
        "message": f"Hoppy jumped! Quest '{quest['title']}' completed.",
        "user": user
    }