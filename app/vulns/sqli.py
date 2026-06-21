from sqlalchemy import text
from app.database import engine

def login_sqli(username: str, password: str):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM users WHERE username=:u AND password=:p"),
            {"u": username, "p": password}
        )
        row = result.fetchone()
        return dict(row._mapping) if row else None

def search_products_sqli(search_term: str):
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT * FROM products WHERE name LIKE :s"),
            {"s": f"%{search_term}%"}
        )
        return [dict(row._mapping) for row in result]
