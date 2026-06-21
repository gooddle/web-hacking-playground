from fastapi import APIRouter, Request, UploadFile, File, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.vulns.file_upload import save_avatar_vulnerable

router = APIRouter(prefix="/users", tags=["users"])
templates = Jinja2Templates(directory="app/templates")

@router.get("/profile", response_class=HTMLResponse)
async def profile(request: Request):
    return templates.TemplateResponse("profile.html", {"request": request})

@router.post("/avatar")
async def upload_avatar(request: Request, file: UploadFile = File(...)):
    avatar_url = await save_avatar_vulnerable(file)
    return templates.TemplateResponse(
        "profile.html", {"request": request, "avatar_url": avatar_url}
    )
