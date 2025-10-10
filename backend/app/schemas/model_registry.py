from datetime import datetime
from typing import Optional
from pydantic import BaseModel


class ModelCreate(BaseModel):
    name: str
    version: str
    framework: Optional[str] = None
    description: Optional[str] = None


class ModelRead(BaseModel):
    id: int
    name: str
    version: str
    framework: Optional[str] = None
    description: Optional[str] = None
    uri: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True
