from sqlalchemy.orm import Session
from app.models.user import User

def promote_user_vulnerable(user_id: int, role: str, db: Session):
    """권한 상승 취약: 요청자가 admin인지 확인 안 함"""
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.role = role
        db.commit()
    return user
