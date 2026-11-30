import os
import time
from pathlib import Path
from types import TracebackType
from typing import Any

from utils.log import logger


class FileContextManager:
    """відкриття та закриття файлів"""

    def __init__(
        self,
        filepath: str | Path,
        mode: str = "r",
        encoding: str | None = "utf-8",
        **kwargs: Any,
    ) -> None:
        self.filepath = Path(filepath)
        self.mode = mode
        self.encoding = encoding
        self.kwargs = kwargs
        self.file: Any = None

    def __enter__(self) -> Any:
        open_kwargs = dict(self.kwargs)
        if "b" not in self.mode and self.encoding is not None:
            open_kwargs["encoding"] = self.encoding
        self.file = open(self.filepath, self.mode, **open_kwargs)
        return self.file

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        if self.file is not None:
            self.file.close()
        if exc_type is not None:
            logger.error(f"помилка у FileContextManager: {exc_val}")
        return False


class ExecutionTimer:
    """вимірювання часу виконання операції"""

    def __init__(self, name: str = "Operation") -> None:
        self.name = name
        self.start: float = 0.0

    def __enter__(self) -> "ExecutionTimer":
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        elapsed = time.perf_counter() - self.start
        logger.info(f"[{self.name}] час {elapsed:.4f}")
        return False


class DirectoryContextManager:
    """зміна робочої директорії з поверненням попередньої"""

    def __init__(self, target_dir: str | Path) -> None:
        self.target = Path(target_dir).resolve()
        self.original = Path.cwd()

    def __enter__(self) -> "DirectoryContextManager":
        if not self.target.is_dir():
            raise NotADirectoryError(f"{self.target} не є директорією")
        os.chdir(self.target)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        os.chdir(self.original)
        return False


class TimerContext(ExecutionTimer):
    """контекстний менеджер для заміру часу"""
    pass


class TemporaryDirectoryContext(DirectoryContextManager):
    """контекстний менеджер для тимчасової зміни директорії"""
    pass


class LoggingContext:
    """логування початку та завершення операції"""

    def __init__(self, action: str) -> None:
        self.action = action

    def __enter__(self) -> "LoggingContext":
        logger.info(f"початок {self.action}")
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        if exc_type is not None:
            logger.error(f"помилка в {self.action}: {exc_val}")
        else:
            logger.info(f"успішно {self.action}")
        return False


class ExceptionHandlingContext:
    """перехоплення та логування вказаних винятків"""

    def __init__(self, *exceptions: type[BaseException]) -> None:
        self.exceptions = exceptions

    def __enter__(self) -> "ExceptionHandlingContext":
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        if exc_type is not None and issubclass(exc_type, self.exceptions):
            exc_name = exc_type.__name__
            logger.warning(f"перехоплено {exc_name}: {exc_val}")
            return True
        return False