
from pydantic import BaseModel, field_validator
from datetime import datetime
from typing import Optional
from uuid import UUID

class BookUpdate(BaseModel):
    title: Optional[str] = None
    author: Optional[str] = None
    genre: Optional[str] = None
    init_date: Optional[datetime] = None
    finish_date: Optional[datetime] = None


class BookCreate(BaseModel):
    title: str
    author: str
    genre: str
    init_date: datetime
    finish_date: datetime

    @field_validator("finish_date")
    @classmethod
    def finish_after_init(cls, v, info):
        if "init_date" in info.data and v < info.data["init_date"]:
            raise ValueError("init_date must be after finish_date")
        return v

class BookRead(BaseModel):
    id: UUID
    title: str
    author: str
    genre: str
    init_date: datetime
    finish_date: Optional[datetime] = None

    class Config:
        from_attributes = True