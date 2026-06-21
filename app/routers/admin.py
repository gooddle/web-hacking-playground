from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.vulns.privilege_escalation import promote_user_vulnerable

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")

def get_current_user_id_from_request(request: Request) -> int | None:
    from jose import jwt, JWTError
    from app.config import settings
    token = request.cookies.get("access_token")
    if not token:
        return None
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=["HS256"])
        sub = payload.get("sub")
        return int(sub) if sub is not None else None
    except JWTError:
        return None

@router.get("", response_class=HTMLResponse)
async def admin_panel(request: Request, db: Session = Depends(get_db)):
    requester_id = get_current_user_id_from_request(request)
    if requester_id is None:
        return HTMLResponse("로그인이 필요합니다", status_code=401)
    requester = db.query(User).filter(User.id == requester_id).first()
    if not requester or requester.role != "admin":
        return HTMLResponse("관리자만 접근 가능합니다", status_code=403)
    users = db.query(User).all()
    return templates.TemplateResponse("admin.html", {"request": request, "users": users})

@router.post("/promote")
async def promote(
    request: Request,
    user_id: int = Form(...),
    role: str = Form(...),
    db: Session = Depends(get_db),
):
    requester_id = get_current_user_id_from_request(request)
    if requester_id is None:
        return HTMLResponse("로그인이 필요합니다", status_code=401)
    try:
        promote_user_vulnerable(user_id, role, db, requester_id=requester_id)
    except PermissionError as e:
        return HTMLResponse(str(e), status_code=403)
    return RedirectResponse(url="/admin", status_code=302)
