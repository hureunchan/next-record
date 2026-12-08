"""시간 변환, 날짜 검증처럼 여러 곳에서 쓰이는 작은 함수 모음입니다."""

import re
from datetime import datetime

# 정규표현식: "분:초" 모양 (예: 29:50, 5:07, 120:00)
#   \d{1,3} : 숫자 1~3자리 (분)
#   [0-5]\d : 00~59 (초)
TIME_PATTERN = re.compile(r"^(\d{1,3}):([0-5]\d)$")

# 정규표현식: "YYYY-MM-DD" 모양 (예: 2026-12-02)
DATE_PATTERN = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def time_to_seconds(text):
    """'29:50' 같은 문자열을 초 단위 정수(1790)로 바꿉니다.

    형식이 틀리면 ValueError 를 일으킵니다.
    """
    text = text.strip()
    match = TIME_PATTERN.match(text)
    if match is None:
        raise ValueError("기록은 '분:초' 형식으로 입력하세요. 예) 29:50")

    minutes = int(match.group(1))
    seconds = int(match.group(2))
    total = minutes * 60 + seconds

    if total == 0:
        raise ValueError("0초 기록은 입력할 수 없습니다.")
    return total


def seconds_to_time(total_seconds):
    """초(1776)를 '29분 36초' 모양의 문자열로 바꿉니다."""
    total = int(round(total_seconds))
    minutes, seconds = divmod(total, 60)
    return f"{minutes}분 {seconds}초"


def seconds_to_clock(total_seconds):
    """초(1776)를 '29:36' 모양의 문자열로 바꿉니다. (그래프 눈금용)"""
    total = int(round(total_seconds))
    minutes, seconds = divmod(total, 60)
    return f"{minutes}:{seconds:02d}"


def check_date(text):
    """'2026-12-02' 같은 날짜 문자열이 올바른지 검사합니다.

    1단계: 정규표현식으로 모양 검사
    2단계: datetime 으로 실제 있는 날짜인지 검사 (예: 2월 30일은 없음)
    올바르면 문자열을 그대로 돌려주고, 틀리면 ValueError 를 일으킵니다.
    """
    text = text.strip()
    if DATE_PATTERN.match(text) is None:
        raise ValueError("날짜는 YYYY-MM-DD 형식으로 입력하세요. 예) 2026-12-02")

    try:
        datetime.strptime(text, "%Y-%m-%d")
    except ValueError:
        raise ValueError("실제로 존재하지 않는 날짜입니다.")
    return text


def check_event_name(text):
    """종목 이름이 비어 있지 않은지 검사하고, 앞뒤 공백을 지워서 돌려줍니다."""
    text = text.strip()
    if text == "":
        raise ValueError("종목 이름을 입력해야 합니다. 예) 5km 달리기")
    return text
