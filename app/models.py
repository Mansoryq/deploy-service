from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from .database import Base

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    hashed_password = Column(String)

class Project(Base):
    __tablename__ = "projects"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    git_url = Column(String)
    docker_image = Column(String)
    container_id = Column(String)
    port = Column(Integer)
    status = Column(String, default="stopped")  # running, stopped, error
    owner_id = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())