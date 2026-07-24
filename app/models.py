from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    name = Column(String)

    level = Column(Integer, default=1)

    xp = Column(Integer, default=0)

    coins = Column(Integer, default=0)

    jumps = Column(Integer, default=0)

    streak = Column(Integer, default=0)