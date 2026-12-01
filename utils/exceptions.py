class FileManagerError(Exception):
    """базовий виняток для файлового менеджера"""
    pass


class SafeWriteError(FileManagerError):
    """помилка під час безпечного запису файлу"""
    pass