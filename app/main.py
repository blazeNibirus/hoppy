from fastapi import Depends, FastAPI
from sqlalchemy.orm import Session

from .database import Base, SessionLocal, engine
from .models import User
from .schemas import UserCreate

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="HOPPY API",
    version="0.3.0"
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {
        "message": "HOPPY Backend Ready 🚀"
    }


@app.post("/users")
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        name=user.name,
        level=1,
        xp=0,
        coins=0,
        jumps=0,
        streak=0
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "id": new_user.id,
        "name": new_user.name
    }


@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()