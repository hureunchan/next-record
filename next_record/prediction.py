"""numpy 의 polyfit 으로 다음 기록을 예측하는 모듈입니다. (1차 추세선)"""

import numpy as np

from .config import MIN_RECORDS_FOR_PREDICTION


def predict_next(event_records):
    """날짜순으로 정렬된 한 종목의 기록으로 다음 기록을 예측합니다.

    기록이 3개 미만이면 None 을 돌려줍니다.
    충분하면 (예측 기록(초), 기울기 a, 절편 b) 를 돌려줍니다.
    """
    count = len(event_records)
    if count < MIN_RECORDS_FOR_PREDICTION:
        return None

    # x : 회차 (1, 2, 3, ...)   y : 기록(초)
    x = list(range(1, count + 1))
    y = [record["record_sec"] for record in event_records]

    # 모든 점에 가장 가까운 직선 y = a * x + b 구하기
    a, b = np.polyfit(x, y, 1)

    # 다음 회차(count + 1)를 직선에 넣어 예측값 계산
    next_x = count + 1
    predicted = a * next_x + b

    # 기울기가 아주 가파르면 예측값이 0 이하가 될 수 있으므로 최소 1초로 보정
    if predicted < 1:
        predicted = 1.0

    return float(predicted), float(a), float(b)
