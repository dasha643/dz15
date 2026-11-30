import shutil
from pathlib import Path

from utils.context_managers import FileContextManager


def create_file(path: str | Path) -> None:
    with FileContextManager(path, "w", encoding="utf-8"):
        pass


def read_file(path: str | Path) -> str:
    with FileContextManager(path, "r", encoding="utf-8") as file:
        return file.read()


def write_file(path: str | Path, data: str) -> None:
    with FileContextManager(path, "w", encoding="utf-8") as file:
        file.write(data)


def append_file(path: str | Path, data: str) -> None:
    with FileContextManager(path, "a", encoding="utf-8") as file:
        file.write(data)


def copy_file(src: str | Path, dst: str | Path) -> None:
    shutil.copyfile(src, dst)


def move_file(src: str | Path, dst: str | Path) -> None:
    shutil.move(src, dst)


def delete_file(path: str | Path) -> None:
    Path(path).unlink()