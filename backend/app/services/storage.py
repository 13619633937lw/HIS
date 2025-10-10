import hashlib
import os
from pathlib import Path
from typing import Tuple

from app.core.config import settings


def ensure_storage_root() -> Path:
    root = Path(settings.storage_root)
    root.mkdir(parents=True, exist_ok=True)
    return root


def save_upload(file_obj, filename: str) -> Tuple[Path, int, str]:
    root = ensure_storage_root()
    target = root / filename
    hasher = hashlib.sha256()
    size = 0
    with open(target, "wb") as f:
        while True:
            chunk = file_obj.read(1024 * 1024)
            if not chunk:
                break
            size += len(chunk)
            hasher.update(chunk)
            f.write(chunk)
    return target, size, hasher.hexdigest()
