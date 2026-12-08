"""matplotlib 으로 기록 변화 그래프를 그리는 모듈입니다."""

import os

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.ticker import FuncFormatter

from .config import DATA_DIR, GRAPH_FILE
from .utils import seconds_to_clock


def set_korean_font():
    """컴퓨터에 설치된 한글 글꼴을 찾아 그래프에 적용합니다.

    찾으면 True, 못 찾으면 False 를 돌려줍니다.
    (못 찾으면 그래프 글자를 영어로 표시해서 글자 깨짐을 막습니다.)
    """
    candidates = [
        "NanumGothic",
        "NanumBarunGothic",
        "Malgun Gothic",
        "AppleGothic",
        "Noto Sans CJK KR",
        "Noto Sans KR",
    ]
    installed = {font.name for font in font_manager.fontManager.ttflist}

    for name in candidates:
        if name in installed:
            plt.rcParams["font.family"] = name
            plt.rcParams["axes.unicode_minus"] = False
            return True
    return False


def draw_graph(event, event_records, prediction=None):
    """기록 변화 그래프를 그려서 화면에 보여주고 PNG 파일로도 저장합니다.

    event         : 종목 이름
    event_records : 날짜순으로 정렬된 그 종목의 기록 리스트
    prediction    : predict_next() 의 결과 (없으면 None)
    저장된 그림 파일의 경로를 돌려줍니다.
    """
    use_korean = set_korean_font()

    count = len(event_records)
    x = list(range(1, count + 1))
    y = [record["record_sec"] for record in event_records]

    fig, ax = plt.subplots(figsize=(8, 5))

    # 실제 기록: 점 + 선
    label_record = "기록" if use_korean else "Record"
    ax.plot(x, y, marker="o", color="tab:blue", label=label_record)

    # 예측 결과가 있으면 추세선과 예측 점을 함께 그림
    last_x = count
    if prediction is not None:
        predicted, a, b = prediction
        last_x = count + 1

        trend_x = [1, last_x]
        trend_y = [a * 1 + b, a * last_x + b]
        label_trend = "추세선" if use_korean else "Trend line"
        ax.plot(
            trend_x, trend_y, linestyle="--", color="gray", label=label_trend
            )

        label_pred = "예측값" if use_korean else "Prediction"
        ax.scatter([last_x], [predicted], color="tab:red", s=100, zorder=5,
                   label=label_pred)
        ax.annotate(seconds_to_clock(predicted), (last_x, predicted),
                    textcoords="offset points", xytext=(0, 12), ha="center")

    # 세로축 눈금을 '29:50' 처럼 분:초 모양으로 표시
    ax.yaxis.set_major_formatter(
        FuncFormatter(lambda value, position: seconds_to_clock(value))
    )
    ax.set_xticks(list(range(1, last_x + 1)))

    if use_korean:
        ax.set_title(f"{event} 기록 변화")
        ax.set_xlabel("회차")
        ax.set_ylabel("기록 (분:초)")
    else:
        ax.set_title("Record Trend")
        ax.set_xlabel("Attempt")
        ax.set_ylabel("Time (min:sec)")

    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()

    os.makedirs(DATA_DIR, exist_ok=True)
    fig.savefig(GRAPH_FILE, dpi=150)
    plt.show()
    plt.close(fig)
    return GRAPH_FILE
