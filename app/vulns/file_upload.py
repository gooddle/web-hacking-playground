import shutil
from pathlib import Path
from fastapi import UploadFile

async def save_avatar_vulnerable(file: UploadFile) -> str:
    """
    파일 업로드 취약:
    1. 확장자/MIME 검증 없음 → .html 업로드 후 XSS 가능
    2. 파일명 그대로 사용 → Path Traversal: filename=../../app/main.py
    """
    upload_dir = Path("app/static/uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    dest = upload_dir / file.filename  # Path Traversal 취약
    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return f"/static/uploads/{file.filename}"
