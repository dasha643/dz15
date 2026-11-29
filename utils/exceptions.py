class FileManagerError(Exception):
    """виняток для додатку"""
    pass

class SafeWriteError(FileManagerError):
    """помилка при безпечному записі файлу"""
    pass