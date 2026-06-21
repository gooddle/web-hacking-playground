from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.user import User
from app.vulns.sqli import login_sqli
from app.config import settings
from jose import jwt

router = APIRouter(prefix="/auth", tags=["auth"])
templates = Jinja2Templates(directory="app/templates")

def create_token(user_id: int, username: str, role: str) -> str:
    payload = {"sub": str(user_id), "username": username, "role": role}
    return jwt.encode(payload, settings.secret_key, algorithm="HS256")

@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse("login.html", {"request": request})

@router.post("/login")
async def login(
    request: Request,
    username: str = Form(...),
    password: str = Form(...),
):
    user = login_sqli(username, password)  # 취약: SQLi
    if not user:
        return templates.TemplateResponse(
            "login.html", {"request": request, "error": "Invalid credentials"}
        )
    token = create_token(user["id"], user["username"], user["role"])
    resp = RedirectResponse(url="/products", status_code=302)
    resp.set_cookie("access_token", token)
    return resp

@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    return templates.TemplateResponse("register.html", {"request": request})

@router.post("/register")
async def register(
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = User(username=username, email=email, password=password, role="user")
    db.add(user)
    db.commit()
    return RedirectResponse(url="/auth/login", status_code=302)

@router.get("/logout")
async def logout():
    resp = RedirectResponse(url="/", status_code=302)
    resp.delete_cookie("access_token")
    return resp
