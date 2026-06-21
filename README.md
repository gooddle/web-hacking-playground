# ShopPwn — 취약한 쇼핑몰 해킹 하네스

웹 모의해킹 실습을 위한 의도적으로 취약한 쇼핑몰 앱.

## 취약점 목록

| # | 취약점 | 난이도 | 엔드포인트 |
|---|--------|--------|-----------|
| 1 | SQL Injection (검색) | 초급 | GET /products?search= |
| 2 | SQL Injection (로그인) | 초급 | POST /auth/login |
| 3 | Stored XSS | 초급 | POST /products/{id}/review |
| 4 | IDOR | 초급 | GET /orders/{id} |
| 5 | JWT alg:none | 중급 | Authorization / Cookie |
| 6 | JWT weak secret | 중급 | Authorization / Cookie |
| 7 | SSRF | 중급 | POST /products/fetch-image |
| 8 | Unrestricted File Upload | 중급 | POST /users/avatar |
| 9 | Privilege Escalation | 고급 | POST /admin/promote |
| 10 | Business Logic | 고급 | POST /orders/checkout |

## 실행 방법

```bash
git checkout main
cp .env.example .env
docker compose up --build
docker compose run --rm seed
```

접속: http://localhost:8000

| 계정 | 비밀번호 | 역할 |
|------|---------|------|
| alice | alice123 | user |
| bob | bob123 | admin |

## 공격 실습

```bash
bash exploits/01_sqli_search.sh
python exploits/02_sqli_login.py
# ...
```

## 패치 버전

```bash
git checkout patched
docker compose up
```

## 브랜치 구조
- `main`: 취약 버전 (공격 실습용)
- `patched`: 패치 적용 버전 (PR diff로 코드 비교)
