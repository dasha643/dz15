import shutil
from pathlib import Path

from utils.context_managers import FileContextManager


def create_file(path: str | Path) -> None:
    """створює порожній файл або очищає вміст"""

    with FileContextManager(path, "w", encoding="utf-8"):
        pass


def read_file(path: str | Path) -> str:
    """читає вміст файлу як текст"""

    with FileContextManager(path, "r", encoding="utf-8") as file:
        return file.read()


def write_file(path: str | Path, data: str) -> None:
    """записує дані у файл, перезаписуючи вміст"""

    with FileContextManager(path, "w", encoding="utf-8") as file:
        file.write(data)


def append_file(path: str | Path, data: str) -> None:
    """дописує дані в кінець файлу"""

    with FileContextManager(path, "a", encoding="utf-8") as file:
        file.write(data)


def copy_file(src: str | Path, dst: str | Path) -> None:
    """копіює вміст файлу"""

    shutil.copyfile(src, dst)


def move_file(src: str | Path, dst: str | Path) -> None:
    """переміщує файл або директорію"""

    shutil.move(src, dst)


def delete_file(path: str | Path) -> None:
    """видаляє файл"""

    Path(path).unlink()