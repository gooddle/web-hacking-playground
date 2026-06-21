from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional
from app.database import get_db
from app.models.order import Order, OrderItem
from app.vulns.idor import get_order_without_auth_check
from app.vulns.business_logic import apply_coupon_vulnerable

router = APIRouter(prefix="/orders", tags=["orders"])
templates = Jinja2Templates(directory="app/templates")

def get_current_user_id(request: Request) -> Optional[int]:
    from jose import jwt, JWTError
    from app.config import settings
    token = request.cookies.get("access_token")
    if not token:
        return None
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=["HS256"])
        return int(payload.get("sub", 0))
    except JWTError:
        return None

@router.get("", response_class=HTMLResponse)
async def list_orders(request: Request, db: Session = Depends(get_db)):
    user_id = get_current_user_id(request)
    orders = db.query(Order).filter(Order.user_id == user_id).all()
    return templates.TemplateResponse("orders.html", {"request": request, "orders": orders})

@router.get("/{order_id}", response_class=HTMLResponse)
async def get_order(request: Request, order_id: int, db: Session = Depends(get_db)):
    user_id = get_current_user_id(request)
    order = get_order_without_auth_check(order_id, db, user_id=user_id)
    if order is None:
        from fastapi.responses import HTMLResponse
        return HTMLResponse("<h2>접근 거부 또는 주문 없음</h2>", status_code=403)
    return templates.TemplateResponse("order_detail.html", {"request": request, "order": order})

@router.post("/checkout")
async def checkout(
    request: Request,
    product_id: int = Form(...),
    quantity: int = Form(...),
    total_price: float = Form(...),  # 취약: 클라이언트에서 가격 수신
    coupon_code: str = Form(""),
    db: Session = Depends(get_db),
):
    user_id = get_current_user_id(request) or 1
    final_price = apply_coupon_vulnerable(total_price, coupon_code, db)  # 취약: 비즈니스 로직
    order = Order(user_id=user_id, total_price=final_price, status="pending")
    db.add(order)
    db.flush()
    item = OrderItem(order_id=order.id, product_id=product_id, quantity=quantity, price=total_price)
    db.add(item)
    db.commit()
    return RedirectResponse(url=f"/orders/{order.id}", status_code=302)
