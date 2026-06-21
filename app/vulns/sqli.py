from sqlalchemy import text
from app.database import engine

def login_sqli(username: str, password: str):
    """SQLi 취약: 직접 문자열 삽입. 공격: username=' OR 1=1--"""
    with engine.connect() as conn:
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        result = conn.execute(text(query))
        row = result.fetchone()
        return dict(row._mapping) if row else None

def search_products_sqli(search_term: str):
    """SQLi 취약: LIKE 절에 입력값 직접 삽입"""
    with engine.connect() as conn:
        query = f"SELECT * FROM products WHERE name LIKE '%{search_term}%'"
        result = conn.execute(text(query))
        return [dict(row._mapping) for row in result]
