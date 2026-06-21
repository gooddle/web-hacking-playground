import shutil, uuid
from pathlib import Path
from fastapi import UploadFile

ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png", ".gif", ".webp"}

async def save_avatar_vulnerable(file: UploadFile) -> str:
    ext = Path(file.filename).suffix.lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise ValueError(f"허용되지 않는 확장자: {ext}")
    safe_name = f"{uuid.uuid4()}{ext}"  # Path Traversal 방지
    upload_dir = Path("app/static/uploads")
    upload_dir.mkdir(parents=True, exist_ok=True)
    dest = upload_dir / safe_name
    with open(dest, "wb") as f:
        shutil.copyfileobj(file.file, f)
    return f"/static/uploads/{safe_name}"
