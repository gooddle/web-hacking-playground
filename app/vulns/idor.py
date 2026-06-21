from sqlalchemy.orm import Session
from app.models.order import Order

def get_order_without_auth_check(order_id: int, db: Session):
    """IDOR 취약: user_id 소유권 확인 없이 order 반환"""
    return db.query(Order).filter(Order.id == order_id).first()
