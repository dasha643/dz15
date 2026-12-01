from pathlib import Path


def create_dir(path: str | Path) -> None:
    """створює директорію разом з усіма батьківськими директоріями"""

    Path(path).mkdir(parents=True, exist_ok=False)


def delete_empty_dir(path: str | Path) -> None:
    """видаляє порожню директорію"""

    Path(path).rmdir()


def list_files(path: str | Path) -> list[str]:
    """повертає імена файлів у вказаній директорії"""

    return [p.name for p in Path(path).iterdir() if p.is_file()]


def recursive_search(path: str | Path, pattern: str) -> list[str]:
    """рекурсивно шукає файли за шаблоном"""

    return [str(p) for p in Path(path).rglob(pattern)]


def get_file_size(path: str | Path) -> int:
    """повертає розмір файлу в байтах"""

    return Path(path).stat().st_size


def get_file_extension(path: str | Path) -> str:
    """повертає розширення файлу разом із крапкою"""

    return Path(path).suffix