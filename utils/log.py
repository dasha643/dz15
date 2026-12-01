import logging


def logger_setup() -> logging.Logger:
    """налаштовує та повертає логер для файлового менеджера"""

    logger = logging.getLogger("filemanager")
    logger.setLevel(logging.INFO)
    if not logger.handlers:
        console_handler = logging.StreamHandler()
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        console_handler.setFormatter(formatter)
        logger.addHandler(console_handler)
    return logger


logger = logger_setup()