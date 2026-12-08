"""pandas 로 평균, 최고 기록, 향상률을 계산하는 모듈입니다.

이 프로그램의 기록은 '시간(초)'이므로 숫자가 작을수록 더 좋은 기록입니다.
"""

import pandas as pd


def summarize_by_event(records):
    """종목별 횟수, 평균, 최고(가장 짧은), 최저(가장 긴) 기록을 구합니다.

    결과는 종목 이름이 줄 이름인 pandas 표(DataFrame)입니다.
    기록이 하나도 없으면 None 을 돌려줍니다.
    """
    if len(records) == 0:
        return None

    table = pd.DataFrame(records)
    grouped = table.groupby("event")["record_sec"]
    summary = grouped.agg(["count", "mean", "min", "max"])
    return summary


def calc_improvement(event_records):
    """첫 기록 대비 가장 최근 기록의 향상률(%)을 구합니다.

    시간 기록은 줄어들수록 좋아진 것이므로
        (처음 - 최근) / 처음 * 100
    으로 계산합니다. 양수면 빨라진 것, 음수면 느려진 것입니다.
    기록이 2개 미만이면 None 을 돌려줍니다.
    """
    if len(event_records) < 2:
        return None

    first = event_records[0]["record_sec"]
    latest = event_records[-1]["record_sec"]
    return (first - latest) / first * 100
