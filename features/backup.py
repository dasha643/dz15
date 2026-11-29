import shutil
from pathlib import Path


def backup_directory(src_dir: str, backup_dir: str) -> list:
    src, dst = Path(src_dir), Path(backup_dir)
    dst.mkdir(parents=True, exist_ok=True)
    report = []

    for item in src.rglob('*'):
        if item.is_file():
            rel_path = item.relative_to(src)
            target = dst / rel_path
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(item, target)

            if item.stat().st_size == target.stat().st_size and item.stat().st_mtime == target.stat().st_mtime:
                report.append(f"успішно {rel_path}")
            else:
                report.append(f"помилка {rel_path}")
    return report


def restore_file(backup_path: str, original_path: str):
    shutil.copy2(backup_path, original_path)