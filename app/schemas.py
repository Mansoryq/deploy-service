from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class ProjectCreate(BaseModel):
    git_url: str
    port: int

class ProjectResponse(BaseModel):
    id: int
    name: str
    git_url: str
    port: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True