from sqlalchemy.orm import Session
from app.models.coupon import Coupon

def apply_coupon_vulnerable(total_price: float, coupon_code: str, db: Session, user_id: int = None) -> float:
    from app.models.coupon import CouponRedemption
    if total_price < 0:
        raise ValueError("가격은 음수가 될 수 없습니다")
    if not coupon_code:
        return total_price
    coupon = db.query(Coupon).filter(Coupon.code == coupon_code).first()
    if not coupon:
        raise ValueError("유효하지 않은 쿠폰입니다")

    # Patched: check per-user redemption
    if user_id is not None:
        already_used = db.query(CouponRedemption).filter(
            CouponRedemption.coupon_id == coupon.id,
            CouponRedemption.user_id == user_id,
        ).first()
        if already_used:
            raise ValueError("이미 사용한 쿠폰입니다")

    final_price = max(0, total_price - coupon.discount)  # Patched: prevent negative price

    # Record redemption
    if user_id is not None:
        redemption = CouponRedemption(coupon_id=coupon.id, user_id=user_id)
        db.add(redemption)
        # Let the caller commit atomically with the order

    return final_price
