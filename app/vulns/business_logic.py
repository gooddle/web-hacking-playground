from sqlalchemy.orm import Session
from app.models.coupon import Coupon

def apply_coupon_vulnerable(total_price: float, coupon_code: str, db: Session) -> float:
    if total_price < 0:
        raise ValueError("가격은 음수가 될 수 없습니다")
    if not coupon_code:
        return total_price
    coupon = db.query(Coupon).filter(Coupon.code == coupon_code).first()
    if coupon:
        return max(0, total_price - coupon.discount)  # 음수 방지
    return total_price
