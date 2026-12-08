"""프로그램 전체에서 함께 쓰는 설정값(상수)을 모아 둔 파일입니다."""

import os

# 이 파일(config.py)이 들어 있는 폴더: next_record/
PACKAGE_DIR = os.path.dirname(os.path.abspath(__file__))

# 프로젝트 맨 위 폴더: next-record/
BASE_DIR = os.path.dirname(PACKAGE_DIR)

# 기록 파일과 그래프 그림이 저장될 위치
DATA_DIR = os.path.join(BASE_DIR, "data")
DATA_FILE = os.path.join(DATA_DIR, "records.csv")
GRAPH_FILE = os.path.join(DATA_DIR, "graph.png")

# CSV 파일의 첫 줄(제목줄)에 들어갈 칸 이름
FIELDNAMES = ["date", "event", "record_sec"]

# 예측에 필요한 최소 기록 개수
MIN_RECORDS_FOR_PREDICTION = 3
