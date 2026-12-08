"""기록을 CSV 파일에 저장하고 불러오는 모듈입니다.

기록 한 건은 딕셔너리 하나로 표현합니다.
    {"date": "2026-10-01", "event": "5km 달리기", "record_sec": 1880}
"""

import csv
import os

from .config import DATA_DIR, DATA_FILE, FIELDNAMES


def ensure_data_file():
    """data 폴더와 records.csv 가 없으면 새로 만듭니다. (제목줄만 있는 빈 파일)"""
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(DATA_FILE):
        with open(DATA_FILE, "w", newline="", encoding="utf-8-sig") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_records():
    """CSV 파일의 모든 기록을 읽어서 딕셔너리 리스트로 돌려줍니다.

    값이 이상한 줄(숫자가 아닌 기록 등)은 건너뜁니다.
    """
    ensure_data_file()

    records = []
    with open(DATA_FILE, "r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
        for row in reader:
            try:
                record = {
                    "date": row["date"].strip(),
                    "event": row["event"].strip(),
                    "record_sec": int(row["record_sec"]),
                }
            except (KeyError, TypeError, ValueError, AttributeError):
                continue  # 문제가 있는 줄은 무시하고 다음 줄로
            records.append(record)
    return records


def save_record(record):
    """기록 한 건을 CSV 파일의 맨 아래에 추가합니다."""
    ensure_data_file()

    with open(DATA_FILE, "a", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writerow(record)
