import json
import csv
from collections import Counter
from utils.context_managers import FileContextManager

def analyze_logs(log_path: str, json_out: str, csv_out: str):
    levels = Counter()
    messages = Counter()

    with FileContextManager(log_path, 'r') as file:
        for line in file:
            parts = line.strip().split(' ', 3)
            if len(parts) >= 4:
                level = parts[2]
                msg = parts[3]
                if level in ['INFO', 'WARNING', 'ERROR']:
                    levels[level] += 1
                messages[msg] += 1

    report = {"levels": dict(levels), "top_messages": messages.most_common(5)}

    with FileContextManager(json_out, 'w') as file:
        json.dump(report, file, indent=4)

    with FileContextManager(csv_out, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Metric", "Value"])
        for key, value in levels.items():
            writer.writerow([key, value])