import json
from pathlib import Path

from features import analyz_log, backup, safe_writer
from services import data_processing, dir_op, file_op
from utils.context_managers import (
    DirectoryContextManager,
    ExceptionHandlingContext,
    ExecutionTimer,
    FileContextManager,
    LoggingContext,
)
from utils.log import logger


def demo_context_managers() -> None:
    logger.info("завдання C")

    with ExecutionTimer("таймер"), LoggingContext("читання файлу"):
        try:
            with FileContextManager("missing.txt", "r"):
                pass
        except FileNotFoundError as exp:
            logger.error(f"оброблено помилку {exp}")

    with ExceptionHandlingContext(FileNotFoundError):
        with FileContextManager("missing.txt", "r"):
            pass
        logger.info(
            "ExceptionHandlingContext успішно перехопив і придушив "
            "FileNotFoundError"
        )

    try:
        with DirectoryContextManager("fake_folder"):
            pass
    except NotADirectoryError as exp:
        logger.error(f"оброблено помилку {exp}")


def demo_basic_operations() -> None:
    logger.info("пункт 1, 2, 3")

    file_op.create_file("demo_file.txt")
    file_op.write_file("demo_file.txt", "початковий текст")
    file_op.append_file("demo_file.txt", "доданий текст")
    content = file_op.read_file("demo_file.txt")
    logger.info(f"пункт 1. вміст файлу {content}")

    file_op.copy_file("demo_file.txt", "demo_copy.txt")
    file_op.move_file("demo_copy.txt", "demo_moved.txt")
    logger.info("пункт 1. копіювання та переміщення виконано")

    file_op.delete_file("demo_moved.txt")
    logger.info("пункт 1. видалення файлу виконано")

    dir_op.create_dir("test_dir_op")
    files_list = dir_op.list_files(".")
    found_txt = dir_op.recursive_search(".", "*.txt")
    file_size = dir_op.get_file_size("demo_file.txt")
    file_ext = dir_op.get_file_extension("demo_file.txt")
    logger.info(f"пункт 2. список файлів у папці {files_list}")
    logger.info(f"пункт 2. рекурсивний пошук {found_txt}")
    logger.info(f"пункт 2. розмір файлу {file_size}")
    logger.info(f"пункт 2. розширення файлу {file_ext}")
    dir_op.delete_empty_dir("test_dir_op")
    logger.info("пункт 2. порожню директорію видалено")

    users = [
        {"name": "Ivan", "age": 25},
        {"name": "Olia", "age": 30},
        {"name": "Petro", "age": 25},
    ]
    data_processing.export_csv("users.csv", users)
    logger.info("пункт 3. експорт у CSV виконано")

    loaded_users = data_processing.read_csv("users.csv")
    logger.info(
        f"пункт 3. читання з CSV, кількість записів {len(loaded_users)}"
    )

    filtered = data_processing.filter_users(loaded_users, "age", "25")
    logger.info(f"пункт 3. фільтрація (вік 25) {filtered}")


    file_op.write_file("users.json", json.dumps(users))
    imported = data_processing.import_json("users.json")
    logger.info(
        f"пункт 3. імпорт JSON виконано. завантажено записів {len(imported)}"
    )


def demo_exceptions() -> None:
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
        dir_op.create_dir("demo_file.txt")
    except FileExistsError:
        logger.error("оброблено FileExistsError. об'єкт вже існує")

    test_dir_path = "test_folder_for_error"
    try:
        Path(test_dir_path).mkdir(exist_ok=True)
        file_op.read_file(test_dir_path)
    except IsADirectoryError:
        logger.error(
            "оброблено IsADirectoryError. вказано директорію замість файлу"
        )
    except PermissionError:
        logger.error(
            "оброблено PermissionError. блокує читання директорії"
        )
    finally:
        if Path(test_dir_path).exists():
            dir_op.delete_empty_dir(test_dir_path)

    try:
        with DirectoryContextManager("main.py"):
            pass
    except NotADirectoryError:
        logger.error(
            "оброблено NotADirectoryError. вказано файл замість директорії"
        )

    file_op.write_file("bad.json", "{invalid_json: True}")
    data_processing.import_json("bad.json")

    try:
        file_op.delete_file("non_existent_file_to_delete.txt")
    except OSError as exp:
        logger.error(f"оброблено загальний OSError {exp}")


def demo_advanced_tasks() -> None:
    logger.info("завдання A, B, D")

    logger.info("завдання A. старт резервного копіювання")
    Path("source_data").mkdir(exist_ok=True)
    file_op.write_file("source_data/test.txt", "Data for backup")
    report = backup.backup_directory("source_data", "backup_data")
    logger.info(f"завдання A. звіт про бекап {report}")
    backup.restore_file("backup_data/test.txt", "source_data/restored.txt")
    logger.info("завдання A. відновлення файлу успішне")

    logger.info("завдання B. старт аналізу логів")
    test_log = (
        "2026-11-29 10:00:00 INFO User logged in\n"
        "2026-11-29 10:01:00 ERROR Database failed\n"
        "2026-11-29 10:02:00 WARNING Low memory"
    )
    file_op.write_file("test.log", test_log)
    analyz_log.analyze_logs("test.log", "report.json", "report.csv")
    logger.info(
        "завдання B. логи проаналізовано. створено report.json та report.csv"
    )

    logger.info("завдання D. старт безпечного запису")
    safe_writer.safe_write("safe_data.txt", "Secure information")
    logger.info("завдання D. безпечний запис виконано")


def main() -> None:
    logger.info("запуск консольного застосунку")

    demo_context_managers()

    demo_basic_operations()

    demo_exceptions()

    demo_advanced_tasks()

    logger.info("всі перевірки було зроблено")


if __name__ == "__main__":
    main()