import os
import time
from pathlib import Path
from utils.log import logger


class FileContextManager:
    """відкриття та закриття файлів"""
    def __init__(self, filepath, mode='r', encoding='utf-8', **kwargs):
        self.filepath = Path(filepath)
        self.mode = mode
        self.encoding = encoding
        self.kwargs = kwargs
        self.file = None

    def __enter__(self):
        try:
            self.file = open(self.filepath, self.mode, encoding=self.encoding, **self.kwargs)
            return self.file
        except FileNotFoundError:
            raise

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.file:
            self.file.close()
        if exc_type:
            logger.error(f"помилка у FileContextManager: {exc_val}")
        return False

class ExecutionTimer:
    """час виконання операції"""
    def __init__(self, name="Operation"):
        self.name = name

    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        logger.info(f"[{self.name}] час {time.perf_counter() - self.start:.4f}")
        return False

class DirectoryContextManager:
    """зміна робочої директорії"""
    def __init__(self, target_dir):
        self.target = Path(target_dir).resolve()
        self.original = Path.cwd()

    def __enter__(self):
        if not self.target.is_dir():
            raise NotADirectoryError(f"{self.target} не є директорією")
        os.chdir(self.target)
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        os.chdir(self.original)
        return False


class TimerContext(ExecutionTimer):
    """завдання с"""
    pass

class TemporaryDirectoryContext(DirectoryContextManager):
    """завдання с"""
    pass

class LoggingContext:
    """логування початку та кінця операції"""
    def __init__(self, action):
        self.action = action

    def __enter__(self):
        logger.info(f"початок {self.action}")
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type:
            logger.error(f"помилка в {self.action}: {exc_val}")
        else:
            logger.info(f"успішно {self.action}")
        return False

class ExceptionHandlingContext:
    """перехоплення винятків"""
    def __init__(self, *exceptions):
        self.exceptions = exceptions

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type and issubclass(exc_type, self.exceptions):
            logger.warning(f"перехоплено {exc_type.__name__}: {exc_val}")
            return True
        return False