import requests as http_requests

def fetch_url_vulnerable(url: str) -> str:
    """
    SSRF 취약: URL 검증 없이 서버에서 임의 URL 요청.
    공격: url=http://169.254.169.254/latest/meta-data/ (AWS 메타데이터)
          url=http://localhost:5432 (내부 DB 포트 접근)
    """
    try:
        resp = http_requests.get(url, timeout=3, allow_redirects=True)
        return resp.text
    except Exception as e:
        return str(e)
