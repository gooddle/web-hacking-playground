import base64
import json

def decode_jwt_no_verify(token: str) -> dict | None:
    """
    JWT alg:none 공격 시연용 디코더.
    헤더 alg를 "none"으로, 서명을 빈 문자열로 변조한 토큰도 수락.
    실제 취약점은 orders.py의 options={"verify_signature": False}에 구현됨.
    """
    try:
        parts = token.split(".")
        if len(parts) < 2:
            return None
        padding = 4 - len(parts[1]) % 4
        decoded = base64.urlsafe_b64decode(parts[1] + "=" * padding)
        return json.loads(decoded)
    except Exception:
        return None
