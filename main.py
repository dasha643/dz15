import json
from pathlib import Path

from utils.log import logger
from utils.context_managers import (
    ExecutionTimer, FileContextManager, DirectoryContextManager,
    LoggingContext, ExceptionHandlingContext
)
from services import file_op, dir_op, data_processing
from features import backup, analyz_log, safe_writer


def demo_context_managers():
    logger.info("завдання C")

    with ExecutionTimer("таймер"), LoggingContext("читання файлу"):
        try:
            with FileContextManager("missing.txt", "r") as file:
                pass
        except FileNotFoundError as exp:
            logger.error(f"оброблено помилку {exp}")

    with ExceptionHandlingContext(FileNotFoundError):
        with FileContextManager("missing.txt", "r") as file:
            pass
        logger.info("ExceptionHandlingContext успішно перехопив і придушив FileNotFoundError")

    try:
        with DirectoryContextManager("fake_folder"):
            pass
    except NotADirectoryError as exp:
        logger.error(f"оброблено помилку {exp}")


def demo_basic_operations():
    logger.info("пункт 1, 2, 3")

    file_op.create_file("demo_file.txt")
    file_op.write_file("demo_file.txt", "початковий текст")
    file_op.append_file("demo_file.txt", "доданий текст")
    logger.info(f"пункт 1. вміст файлу {file_op.read_file('demo_file.txt')}")

    file_op.copy_file("demo_file.txt", "demo_copy.txt")
    file_op.move_file("demo_copy.txt", "demo_moved.txt")
    logger.info("пункт 1. копіювання та переміщення виконано")

    file_op.delete_file("demo_moved.txt")
    logger.info("пункт 1. видалення файлу виконано")

    dir_op.create_dir("test_dir_op")
    logger.info(f"пункт 2. список файлів у папці {dir_op.list_files('.')}")
    logger.info(f"пункт 2. рекурсивний пошук {dir_op.recursive_search('.', '*.txt')}")
    logger.info(f"пункт 2. розмір файлу {dir_op.get_file_size('demo_file.txt')}")
    logger.info(f"пункт 2. розширення файлу {dir_op.get_file_extension('demo_file.txt')}")
    dir_op.delete_empty_dir("test_dir_op")
    logger.info("пункт 2. порожню директорію видалено")

    users = [
        {"name": "Ivan", "age": 25},
        {"name": "Olia", "age": 30},
        {"name": "Petro", "age": 25}
    ]
    data_processing.export_csv("users.csv", users)
    logger.info("пункт 3. експорт у CSV виконано")

    loaded_users = data_processing.read_csv("users.csv")
    logger.info(f"пункт 3. читання з CSV, кількість записів {len(loaded_users)}")

    filtered = data_processing.filter_users(loaded_users, "age", "25")
    logger.info(f"пункт 3. фільтрація (вік 25) {filtered}")

    # Створюємо JSON-файл, щоб імпорт не падав
    file_op.write_file("users.json", json.dumps(users))
    imported = data_processing.import_json("users.json")
    logger.info(f"пункт 3. імпорт JSON виконано. завантажено записів {len(imported)}")


def demo_exceptions():
    logger.info("обробка винятків")

    try:
        file_op.read_file("this_file_does_not_exist.txt")
    except FileNotFoundError:
        logger.error("оброблено FileNotFoundError. файл не знайдено")

    try:
        file_op.create_file("/root/test_permission.txt")
    except PermissionError:
        logger.error("оброблено PermissionError. немає прав доступу")
    except OSError:
        pass

    try:
        file_op.create_file("existing_file.txt")
        file_op.create_file("existing_file.txt")
    except FileExistsError:
        logger.error("оброблено FileExistsError. файл вже існує")

    try:
        test_dir_path = "test_folder_for_error"
        Path(test_dir_path).mkdir(exist_ok=True)
        file_op.read_file(test_dir_path)
    except IsADirectoryError:
        logger.error("оброблено IsADirectoryError. вказано директорію замість файлу")
    except PermissionError:
        logger.error("оброблено PermissionError. блокує читання директорії")
    finally:
        if Path(test_dir_path).exists():
            dir_op.delete_empty_dir(test_dir_path)

    try:
        with DirectoryContextManager("main.py"):
            pass
    except NotADirectoryError:
        logger.error("оброблено NotADirectoryError. вказано файл замість директорії")

    try:
        file_op.write_file("bad.json", "{invalid_json: True}")
        data_processing.import_json("bad.json")
    except json.JSONDecodeError:
        logger.error("оброблено JSONDecodeError. помилка")

    try:
        file_op.delete_file("non_existent_file_to_delete.txt")
    except OSError as exp:
        logger.error(f"оброблено загальний OSError {exp}")


def demo_advanced_tasks():
    logger.info("завдання A, B, D")

    logger.info("завдання A. старт резервного копіювання")
    Path("source_data").mkdir(exist_ok=True)
    file_op.write_file("source_data/test.txt", "Data for backup")
    report = backup.backup_directory("source_data", "backup_data")
    logger.info(f"завдання A. звіт про бекап {report}")
    backup.restore_file("backup_data/test.txt", "source_data/restored.txt")
    logger.info("завдання A. відновлення файлу успішне")

    logger.info("завдання B. старт аналізу логів")
    test_log = "2026-11-29 10:00:00 INFO User logged in\n2026-11-29 10:01:00 ERROR Database failed\n2026-11-29 10:02:00 WARNING Low memory"
    file_op.write_file("test.log", test_log)
    analyz_log.analyze_logs("test.log", "report.json", "report.csv")
    logger.info("завдання B. логи проаналізовано. створено report.json та report.csv")

    logger.info("завдання D. старт безпечного запису")
    safe_writer.safe_write("safe_data.txt", "Secure information")
    logger.info("завдання D. безпечний запис виконано")


def main():
    logger.info("запуск консольного застосунку")

    demo_context_managers()

    demo_basic_operations()

    demo_exceptions()

    demo_advanced_tasks()

    logger.info("всі перевірки було зроблено")


if __name__ == "__main__":
    main()