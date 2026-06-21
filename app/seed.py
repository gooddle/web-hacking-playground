from app.database import SessionLocal, engine, Base
import app.models  # noqa
from app.models.user import User
from app.models.product import Product
from app.models.coupon import Coupon

Base.metadata.create_all(bind=engine)
db = SessionLocal()

if not db.query(User).first():
    db.add_all([
        User(username="alice", email="alice@test.com", password="alice123", role="user"),
        User(username="bob", email="bob@test.com", password="bob123", role="admin"),
    ])
    db.add_all([
        Product(name="노트북", description="고성능 개발용 노트북", price=1500000, stock=10),
        Product(name="마우스", description="무선 마우스", price=35000, stock=50),
        Product(name="키보드", description="기계식 키보드", price=120000, stock=30),
        Product(name="모니터", description="27인치 QHD 모니터", price=450000, stock=15),
        Product(name="헤드셋", description="노이즈 캔슬링 헤드셋", price=280000, stock=20),
    ])
    db.add(Coupon(code="SAVE10", discount=10000))
    db.commit()
    print("Seed data inserted.")
else:
    print("Already seeded.")

db.close()
