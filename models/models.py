from pydantic import BaseModel

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, DeclarativeBase
from typing import Optional

class Base(DeclarativeBase):
    pass

class Hero(BaseModel):
    name: str

class HeroGet(BaseModel):
    name: str | None
    intellegence: int | None
    strength: int | None
    speed: int | None
    power: int | None

class Heroes(Base):
    __tablename__ = "heroes"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(105))
    full_name: Mapped[str] = mapped_column(String(105))
    intellegence: Mapped[int]
    strength: Mapped[int]
    speed: Mapped[int]
    power: Mapped[int]