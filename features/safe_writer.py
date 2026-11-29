import os
import tempfile
import hashlib
from pathlib import Path
from utils.context_managers import FileContextManager
from utils.exceptions import SafeWriteError


def safe_write(target_path: str, data: str):
    target = Path(target_path)

    fd, temp_path = tempfile.mkstemp(dir=target.parent)
    os.close(fd)

    try:
        with FileContextManager(temp_path, 'w') as file:
            file.write(data)

        original_hash = hashlib.sha256(data.encode()).hexdigest()
        with open(temp_path, 'rb') as file:
            if hashlib.sha256(file.read()).hexdigest() != original_hash:
                raise SafeWriteError("нарушена цілісність даних")

        if target.exists():
            target.replace(target.with_suffix('.bak'))

        os.replace(temp_path, target)

    except Exception as exp:
        if os.path.exists(temp_path):
            os.remove(temp_path)
        raise exp