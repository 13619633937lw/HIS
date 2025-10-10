from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class TrainingCreate(BaseModel):
    name: str
    config: Optional[str] = None


class TrainingRead(BaseModel):
    id: int
    name: str
    status: str
    config: Optional[str] = None
    logs_uri: Optional[str] = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
