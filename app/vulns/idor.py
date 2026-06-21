from sqlalchemy.orm import Session
from app.models.order import Order

def get_order_without_auth_check(order_id: int, db: Session, user_id: int = None):
    """패치: user_id 소유권 확인"""
    query = db.query(Order).filter(Order.id == order_id)
    if user_id is not None:   # was: if user_id — falsy for 0 and None
        query = query.filter(Order.user_id == user_id)
    return query.first()
