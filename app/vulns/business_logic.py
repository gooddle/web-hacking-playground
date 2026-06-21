from sqlalchemy.orm import Session
from app.models.coupon import Coupon

def apply_coupon_vulnerable(total_price: float, coupon_code: str, db: Session) -> float:
    """
    비즈니스 로직 취약:
    1. 쿠폰 사용 횟수 추적 없음 → 무제한 중복 사용
    2. total_price를 클라이언트에서 받음 → 가격 조작 가능
    3. 할인 후 음수 허용
    """
    if not coupon_code:
        return total_price
    coupon = db.query(Coupon).filter(Coupon.code == coupon_code).first()
    if coupon:
        return total_price - coupon.discount  # 음수 가능
    return total_price
