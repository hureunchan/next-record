"""기록 리스트를 정렬하고 걸러내는 함수 모음입니다."""


def sort_by_date(records):
    """날짜가 빠른 순서로 정렬한 새 리스트를 돌려줍니다. (lambda 사용)"""
    return sorted(records, key=lambda record: record["date"])


def get_events(records):
    """기록에 들어 있는 종목 이름을 중복 없이, 처음 나온 순서대로 돌려줍니다."""
    events = []
    for record in records:
        if record["event"] not in events:
            events.append(record["event"])
    return events


def filter_by_event(records, event):
    """특정 종목의 기록만 골라서 날짜순으로 돌려줍니다."""
    selected = []
    for record in records:
        if record["event"] == event:
            selected.append(record)
    return sort_by_date(selected)
