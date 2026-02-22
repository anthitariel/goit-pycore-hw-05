import sys
import re
from pathlib import Path

def parse_log_line(line: str) -> dict:
    parts = line.split(" ", 3)
    if len(parts) < 4:
        return {}
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2].upper(),
        "message": parts[3].strip()
    }

def load_logs(file_path: str) -> list:
    logs = []
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line in file:
                parsed = parse_log_line(line)
                if parsed:
                    logs.append(parsed)
    except FileNotFoundError:
        print(f"Помилка: Файл за шляхом {file_path} не знайдено.")
        sys.exit(1)
    return logs

def count_logs_by_level(logs: list) -> dict:
    counts = {}
    for log in logs:
        level = log["level"]
        counts[level] = counts.get(level, 0) + 1
    return counts

def display_log_counts(counts: dict):
    print(f"{'Рівень логування':<17} | {'Кількість':<10}")
    print("-" * 18 + "|" + "-" * 11)
    for level, count in sorted(counts.items(), key=lambda x: x[1], reverse=True):
        print(f"{level:<17} | {count:<10}")

def filter_logs_by_level(logs: list, level: str) -> list:
    return [log for log in logs if log["level"] == level.upper()]

def main():
    if len(sys.argv) < 2:
        print("Використання: python task_3.py [шлях_до_файлу] [рівень]")
        return

    path = sys.argv[1]
    logs = load_logs(path)
    counts = count_logs_by_level(logs)
    display_log_counts(counts)

    if len(sys.argv) > 2:
        level = sys.argv[2]
        filtered = filter_logs_by_level(logs, level)
        if filtered:
            print(f"\nДеталі логів для рівня '{level.upper()}':")
            for log in filtered:
                print(f"{log['date']} {log['time']} - {log['message']}")

if __name__ == "__main__":
    main()