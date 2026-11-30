from pathlib import Path


def create_dir(path: str | Path) -> None:
    Path(path).mkdir(parents=True, exist_ok=False)


def delete_empty_dir(path: str | Path) -> None:
    Path(path).rmdir()


def list_files(path: str | Path) -> list[str]:
    return [p.name for p in Path(path).iterdir() if p.is_file()]


def recursive_search(path: str | Path, pattern: str) -> list[str]:
    return [str(p) for p in Path(path).rglob(pattern)]


def get_file_size(path: str | Path) -> int:
    return Path(path).stat().st_size


def get_file_extension(path: str | Path) -> str:
    return Path(path).suffix