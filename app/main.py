from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.database import engine, Base
import app.models  # noqa: F401 — create_all 전에 모든 모델 등록
from app.routers import auth as auth_router
from app.routers import products as products_router
from app.routers import orders as orders_router
from app.routers import admin as admin_router
from app.routers import users as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="ShopPwn")
app.mount("/static", StaticFiles(directory="app/static"), name="static")
templates = Jinja2Templates(directory="app/templates")

app.include_router(auth_router.router)
app.include_router(products_router.router)
app.include_router(orders_router.router)
app.include_router(admin_router.router)
app.include_router(users_router.router)

@app.get("/")
async def root(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})
