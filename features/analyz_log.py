import csv
import json
from collections import Counter

from utils.context_managers import FileContextManager

LOG_LEVELS = ("INFO", "WARNING", "ERROR")


def analyze_logs(log_path: str, json_out: str, csv_out: str) -> None:
    """аналізує лог-файл та зберігає звіт у JSON і CSV"""

    levels = Counter()
    messages = Counter()

    with FileContextManager(log_path, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.strip().split(" ", 3)
            if len(parts) < 4:
                continue

            level = parts[2]
            msg = parts[3]
            if level in LOG_LEVELS:
                levels[level] += 1
            messages[msg] += 1

    report = {
        "levels": dict(levels),
        "top_messages": messages.most_common(5),
    }

    with FileContextManager(json_out, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    with FileContextManager(csv_out, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "Value"])
        for key, value in levels.items():
            writer.writerow([key, value])