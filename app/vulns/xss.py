def render_review_vulnerable(content: str) -> str:
    """XSS 취약: HTML 이스케이프 없이 원본 반환. 템플릿에서 | safe 필터로 렌더링."""
    return content
