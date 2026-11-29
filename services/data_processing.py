import json
import csv
from utils.context_managers import FileContextManager
from utils.log import logger

def import_json(path: str) -> list:
    try:
        with FileContextManager(path, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError as exp:
        logger.error(f"JSONDecodeError {exp}")
        return []
    except FileNotFoundError:
        logger.error(f"FileNotFoundError файл {path} не знайдено")
        return []

def export_csv(path: str, data: list):
    if not data: return
    with FileContextManager(path, 'w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)

def read_csv(path: str) -> list:
    with FileContextManager(path, 'r') as file:
        return list(csv.DictReader(file))

def filter_users(users: list, key: str, value: any) -> list:
    return [user for user in users if user.get(key) == value]