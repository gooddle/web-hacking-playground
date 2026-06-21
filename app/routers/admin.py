from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.vulns.privilege_escalation import promote_user_vulnerable

router = APIRouter(prefix="/admin", tags=["admin"])
templates = Jinja2Templates(directory="app/templates")

@router.get("", response_class=HTMLResponse)
async def admin_panel(request: Request, db: Session = Depends(get_db)):
    # 취약: 인증/권한 확인 없이 누구나 접근 가능
    users = db.query(User).all()
    return templates.TemplateResponse("admin.html", {"request": request, "users": users})

@router.post("/promote")
async def promote(
    user_id: int = Form(...),
    role: str = Form(...),  # 취약: 클라이언트에서 role 값 직접 수신
    db: Session = Depends(get_db),
):
    promote_user_vulnerable(user_id, role, db)
    return RedirectResponse(url="/admin", status_code=302)
