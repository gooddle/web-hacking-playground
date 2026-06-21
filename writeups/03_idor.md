# IDOR (Insecure Direct Object Reference) — ShopPwn Write-up

## 개요
- **취약점:** Insecure Direct Object Reference (CWE-639)
- **영향:** 다른 사용자의 주문 정보 무단 열람
- **엔드포인트:** `GET /orders/{order_id}`

## 재현 방법

### 다른 사용자의 주문 조회
```bash
# 공격자(user_id=2)가 타인(user_id=1)의 주문 1번을 조회
curl http://localhost:8000/orders/1 \
  --cookie "access_token=<공격자_JWT_토큰>"
# 응답: 피해자의 주문 상세 정보 반환 (소유권 확인 없음)

# 순차적으로 모든 주문 열람 가능 (IDOR 순회)
for i in $(seq 1 100); do
  curl -s http://localhost:8000/orders/$i --cookie "access_token=<공격자_JWT>"
done
```

## 취약한 코드

### `app/vulns/idor.py`
```python
def get_order_without_auth_check(order_id: int, db: Session):
    """IDOR 취약: user_id 소유권 확인 없이 order 반환"""
    return db.query(Order).filter(Order.id == order_id).first()
```

### `app/routers/orders.py`
```python
@router.get("/{order_id}", response_class=HTMLResponse)
async def get_order(request: Request, order_id: int, db: Session = Depends(get_db)):
    order = get_order_without_auth_check(order_id, db)  # 취약: IDOR
    return templates.TemplateResponse("order_detail.html", {"request": request, "order": order})
```

## 패치 코드
```python
def get_order_with_auth_check(order_id: int, user_id: int, db: Session):
    """수정: 현재 로그인 사용자의 소유권 확인 후 반환"""
    return db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == user_id  # 소유권 검증 추가
    ).first()

# 라우터에서 user_id 검증
@router.get("/{order_id}", response_class=HTMLResponse)
async def get_order(request: Request, order_id: int, db: Session = Depends(get_db)):
    user_id = get_current_user_id(request)
    if not user_id:
        return RedirectResponse(url="/auth/login", status_code=302)
    order = get_order_with_auth_check(order_id, user_id, db)
    if not order:
        raise HTTPException(status_code=403, detail="접근 권한이 없습니다.")
    return templates.TemplateResponse("order_detail.html", {"request": request, "order": order})
```

## 원인 / 영향 / 대응
- **원인:** 객체(주문) 조회 시 요청자의 소유권(user_id) 검증을 수행하지 않음
- **영향:** 전체 주문 데이터 열람, 개인정보(배송지, 구매 내역) 유출
- **대응:** 모든 자원 조회에 소유권 검증 추가, 간접 참조 맵(Indirect Reference Map) 사용, 인가(Authorization) 미들웨어 적용
