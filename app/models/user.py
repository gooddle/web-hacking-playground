from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    password = Column(String)  # 평문 저장 — SQLi 데모를 위해 의도적
    role = Column(String, default="user")  # "user" | "admin"
    avatar_url = Column(String, nullable=True)
