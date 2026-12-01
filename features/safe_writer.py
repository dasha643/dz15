import hashlib
import os
import tempfile
from pathlib import Path

from utils.context_managers import FileContextManager
from utils.exceptions import SafeWriteError


def safe_write(target_path: str, data: str) -> None:
    """записує дані у файл з перевіркою цілісності"""

    target = Path(target_path)
    target.parent.mkdir(parents=True, exist_ok=True)

    fd, temp_path_str = tempfile.mkstemp(dir=target.parent)
    os.close(fd)
    temp_path = Path(temp_path_str)

    try:
        with FileContextManager(str(temp_path), "w", encoding="utf-8") as file:
            file.write(data)

        expected_hash = hashlib.sha256(data.encode("utf-8")).hexdigest()
        with temp_path.open("rb") as file:
            actual_hash = hashlib.sha256(file.read()).hexdigest()

        if actual_hash != expected_hash:
            raise SafeWriteError("нарушена цілісність даних")

        if target.exists():
            target.replace(target.with_suffix(".bak"))

        os.replace(temp_path, target)
    except Exception:
        temp_path.unlink(missing_ok=True)
        raise