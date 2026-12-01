import os
import time
from pathlib import Path
from types import TracebackType
from typing import Any

from utils.log import logger


class FileContextManager:
    """контекстний менеджер для відкриття та закриття файлів"""

    def __init__(
        self,
        filepath: str | Path,
        mode: str = "r",
        encoding: str | None = "utf-8",
        **kwargs: Any,
    ) -> None:
        """ініціалізує контекстний менеджер для роботи з файлом"""

        self.filepath = Path(filepath)
        self.mode = mode
        self.encoding = encoding
        self.kwargs = kwargs
        self.file: Any = None

    def __enter__(self) -> Any:
        """відкриває файл і повертає файловий об'єкт"""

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
        """закриває файл і логує виняток, якщо він стався"""

        if self.file is not None:
            self.file.close()
        if exc_type is not None:
            logger.error("помилка у FileContextManager: %s", exc_val)
        return False


class ExecutionTimer:
    """контекстний менеджер для вимірювання часу виконання операції"""

    def __init__(self, name: str = "Operation") -> None:
        """ініціалізує таймер"""

        self.name = name
        self.start: float = 0.0

    def __enter__(self) -> "ExecutionTimer":
        """запускає таймер"""

        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """зупиняє таймер і логує витрачений час"""
        elapsed = time.perf_counter() - self.start
        logger.info("[%s] час %.4f", self.name, elapsed)
        return False


class DirectoryContextManager:
    """контекстний менеджер для тимчасової зміни робочої директорії"""

    def __init__(self, target_dir: str | Path) -> None:
        """ініціалізує менеджер"""

        self.target = Path(target_dir).resolve()
        self.original: Path | None = None

    def __enter__(self) -> "DirectoryContextManager":
        """запам'ятовує поточну директорію та переходить у цільову"""

        if not self.target.is_dir():
            raise NotADirectoryError(f"{self.target} не є директорією")
        self.original = Path.cwd()
        os.chdir(self.target)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """повертається до попередньої робочої директорії"""

        if self.original is not None:
            os.chdir(self.original)
        return False


class LoggingContext:
    """контекстний менеджер для логування початку та завершення операції"""

    def __init__(self, action: str) -> None:
        """ініціалізує менеджер"""

        self.action = action

    def __enter__(self) -> "LoggingContext":
        """логує початок операції"""
        logger.info("початок %s", self.action)
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """логує успішне завершення або помилку операції"""
        if exc_type is not None:
            logger.error("помилка в %s: %s", self.action, exc_val)
        else:
            logger.info("успішно %s", self.action)
        return False


class ExceptionHandlingContext:
    """контекстний менеджер для перехоплення та логування винятків"""

    def __init__(self, *exceptions: type[BaseException]) -> None:
        """ініціалізує менеджер"""

        self.exceptions = exceptions

    def __enter__(self) -> "ExceptionHandlingContext":
        """повертає сам менеджер"""

        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: TracebackType | None,
    ) -> bool:
        """перехоплює виняток, якщо він належить до вказаних типів"""

        if (
            exc_type is not None
            and self.exceptions
            and issubclass(exc_type, self.exceptions)
        ):
            exc_name = exc_type.__name__
            logger.warning("перехоплено %s: %s", exc_name, exc_val)
            return True
        return False