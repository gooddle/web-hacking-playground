from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.product import Product, Review
from app.vulns.sqli import search_products_sqli
from app.vulns.ssrf import fetch_url_vulnerable

router = APIRouter(prefix="/products", tags=["products"])
templates = Jinja2Templates(directory="app/templates")

@router.get("", response_class=HTMLResponse)
async def list_products(request: Request, search: str = "", db: Session = Depends(get_db)):
    if search:
        products = search_products_sqli(search)  # 취약: SQLi
    else:
        products = db.query(Product).all()
    return templates.TemplateResponse(
        "products.html", {"request": request, "products": products, "search": search}
    )

@router.get("/{product_id}", response_class=HTMLResponse)
async def product_detail(request: Request, product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    reviews = db.query(Review).filter(Review.product_id == product_id).all()
    return templates.TemplateResponse(
        "product_detail.html", {"request": request, "product": product, "reviews": reviews}
    )

@router.post("/{product_id}/review")
async def add_review(
    request: Request,
    product_id: int,
    content: str = Form(...),
    db: Session = Depends(get_db),
):
    review = Review(product_id=product_id, user_id=1, content=content)  # 취약: XSS
    db.add(review)
    db.commit()
    product = db.query(Product).filter(Product.id == product_id).first()
    reviews = db.query(Review).filter(Review.product_id == product_id).all()
    return templates.TemplateResponse(
        "product_detail.html", {"request": request, "product": product, "reviews": reviews}
    )

@router.post("/fetch-image")
async def fetch_image(url: str = Form(...)):
    """SSRF 취약: 서버에서 임의 URL 요청"""
    content = fetch_url_vulnerable(url)
    return JSONResponse({"content": content[:500]})
