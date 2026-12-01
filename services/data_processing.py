import csv
import json
from typing import Any

from utils.context_managers import FileContextManager
from utils.log import logger


def import_json(path: str) -> list[Any]:
    """завантажує дані з JSON"""

    try:
        with FileContextManager(path, "r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as exp:
        logger.error(f"JSONDecodeError {exp}")
        return []
    except FileNotFoundError:
        logger.error(f"FileNotFoundError файл {path} не знайдено")
        return []


def export_csv(path: str, data: list[dict[str, Any]]) -> None:
    """експортує список словників у CSV"""

    if not data:
        return

    with FileContextManager(path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def read_csv(path: str) -> list[dict[str, str]]:
    """читає CSV у список словників"""

    with FileContextManager(path, "r", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def filter_users(users: list[dict[str, Any]], key: str, value: Any) -> list[dict[str, Any]]:
    """фільтрує користувачів за значенням ключа"""

    return [user for user in users if user.get(key) == value]