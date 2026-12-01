import shutil
from pathlib import Path


def backup_directory(src_dir: str, backup_dir: str) -> list[str]:
    """створює резервну копію директорії та повертає звіт"""

    src = Path(src_dir)
    dst = Path(backup_dir)
    dst.mkdir(parents=True, exist_ok=True)
    report: list[str] = []

    for item in src.rglob("*"):
        if not item.is_file():
            continue

        rel_path = item.relative_to(src)
        target = dst / rel_path
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)

        src_stat = item.stat()
        dst_stat = target.stat()
        is_synced = (
            src_stat.st_size == dst_stat.st_size
            and src_stat.st_mtime == dst_stat.st_mtime
        )

        if is_synced:
            report.append(f"успішно {rel_path}")
        else:
            report.append(f"помилка {rel_path}")

    return report


def restore_file(backup_path: str, original_path: str) -> None:
    """відновлює файл з резервної копії"""

    shutil.copy2(backup_path, original_path)