from sqlalchemy.orm import Session
from app.models.user import User

def promote_user_vulnerable(user_id: int, role: str, db: Session, requester_id: int = None):
    if requester_id is not None:   # was: if requester_id — falsy for None
        requester = db.query(User).filter(User.id == requester_id).first()
        if not requester or requester.role != "admin":
            raise PermissionError("관리자만 권한 변경 가능합니다")
    user = db.query(User).filter(User.id == user_id).first()
    if user:
        user.role = role
        db.commit()
    return user
