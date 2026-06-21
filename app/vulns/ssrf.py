from urllib.parse import urlparse
import requests as http_requests

ALLOWED_SCHEMES = {"https"}
BLOCKED_HOSTS = {"localhost", "127.0.0.1", "0.0.0.0", "169.254.169.254", "::1"}

def fetch_url_vulnerable(url: str) -> str:
    parsed = urlparse(url)
    if parsed.scheme not in ALLOWED_SCHEMES:
        return "Error: HTTPS만 허용됩니다"
    if parsed.hostname in BLOCKED_HOSTS:
        return "Error: 내부 호스트 접근 불가"
    try:
        resp = http_requests.get(url, timeout=3, allow_redirects=False)
        return resp.text
    except Exception as e:
        return str(e)
