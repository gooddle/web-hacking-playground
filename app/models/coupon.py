from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Coupon(Base):
    __tablename__ = "coupons"

    id = Column(Integer, primary_key=True, index=True)
    code = Column(String, unique=True, index=True)
    discount = Column(Float)
    # 사용 횟수 추적 필드 없음 — 비즈니스 로직 취약점 의도
