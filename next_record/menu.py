"""메뉴 화면을 보여주고, 사용자의 선택에 따라 각 기능을 실행하는 모듈입니다."""

from datetime import date

from . import analysis, plotting, prediction, records, storage
from .config import MIN_RECORDS_FOR_PREDICTION
from .utils import (check_date, check_event_name, seconds_to_time,
                    time_to_seconds)


# ---------------------------------------------------------------
# 입력 도우미 함수 : 올바른 값이 들어올 때까지 다시 물어봅니다 (try-except)
# ---------------------------------------------------------------
def ask_date():
    """날짜를 입력받습니다. 그냥 Enter 를 누르면 오늘 날짜를 사용합니다."""
    while True:
        text = input("날짜 (예: 2026-12-02, 그냥 Enter = 오늘) >> ").strip()
        if text == "":
            return date.today().isoformat()
        try:
            return check_date(text)
        except ValueError as error:
            print("[오류]", error)


def ask_event_name():
    """종목 이름을 입력받습니다."""
    while True:
        text = input("종목 (예: 5km 달리기) >> ")
        try:
            return check_event_name(text)
        except ValueError as error:
            print("[오류]", error)


def ask_time():
    """기록을 '분:초' 로 입력받아 초 단위 숫자로 돌려줍니다."""
    while True:
        text = input("기록 (분:초, 예: 29:50) >> ")
        try:
            return time_to_seconds(text)
        except ValueError as error:
            print("[오류]", error)


def choose_event(events, allow_all=False):
    """종목 목록을 번호와 함께 보여주고 하나를 고르게 합니다.

    allow_all=True  : 0번이 '전체' 이며, 0 을 고르면 "전체" 를 돌려줍니다.
    allow_all=False : 0번이 '돌아가기' 이며, 0 을 고르면 None 을 돌려줍니다.
    """
    print("\n종목을 고르세요.")
    for number, event in enumerate(events, start=1):
        print(f"  {number}. {event}")
    if allow_all:
        print("  0. 전체")
    else:
        print("  0. 돌아가기")

    while True:
        text = input("번호 >> ").strip()
        try:
            number = int(text)
        except ValueError:
            print("[오류] 숫자로 입력하세요.")
            continue

        if number == 0:
            return "전체" if allow_all else None
        if 1 <= number <= len(events):
            return events[number - 1]
        print("[오류] 목록에 있는 번호를 입력하세요.")


# ---------------------------------------------------------------
# 메뉴 1 ~ 5 의 기능 함수
# ---------------------------------------------------------------
def show_menu():
    """메인 메뉴를 출력합니다."""
    print("\n=== NEXT RECORD ===")
    print("1. 기록 입력   2. 기록 조회")
    print("3. 통계 분석   4. 그래프 보기")
    print("5. 다음 기록 예측   0. 종료")


def input_record():
    """메뉴 1: 새 기록을 입력받아 CSV 파일에 저장합니다."""
    print("\n--- 기록 입력 ---")
    record_date = ask_date()
    event = ask_event_name()
    record_sec = ask_time()

    record = {"date": record_date, "event": event, "record_sec": record_sec}
    storage.save_record(record)
    print(f"저장 완료! {record_date} / {event} / {seconds_to_time(record_sec)}")


def show_records():
    """메뉴 2: 저장된 기록을 날짜순으로 보여줍니다."""
    all_records = storage.load_records()
    if len(all_records) == 0:
        print("\n저장된 기록이 없습니다. 먼저 1번 메뉴로 기록을 입력하세요.")
        return

    event = choose_event(records.get_events(all_records), allow_all=True)
    if event == "전체":
        selected = records.sort_by_date(all_records)
    else:
        selected = records.filter_by_event(all_records, event)

    print(f"\n--- 기록 조회 ({event}) ---")
    print(f"{'날짜':<12}{'종목':<14}기록")
    for record in selected:
        print(f"{record['date']:<12}{record['event']:<14}"
              f"{seconds_to_time(record['record_sec'])}")
    print(f"\n총 {len(selected)}건")


def show_stats():
    """메뉴 3: 종목별 평균, 최고 기록, 향상률을 보여줍니다."""
    all_records = storage.load_records()
    summary = analysis.summarize_by_event(all_records)
    if summary is None:
        print("\n저장된 기록이 없습니다. 먼저 1번 메뉴로 기록을 입력하세요.")
        return

    print("\n--- 통계 분석 ---")
    for event, row in summary.iterrows():
        event_records = records.filter_by_event(all_records, event)
        improvement = analysis.calc_improvement(event_records)

        print(f"\n[{event}]")
        print(f"  기록 횟수 : {int(row['count'])}회")
        print(f"  평균 기록 : {seconds_to_time(row['mean'])}")
        print(f"  최고 기록 : {seconds_to_time(row['min'])}")
        print(f"  최저 기록 : {seconds_to_time(row['max'])}")
        print(f"  최근 기록 : {seconds_to_time(event_records[-1]['record_sec'])}")

        if improvement is None:
            print("  향상률    : 기록이 2개 이상 있어야 계산할 수 있습니다.")
        elif improvement >= 0:
            print(f"  향상률    : 처음보다 {improvement:.1f}% 빨라졌습니다.")
        else:
            print(f"  향상률    : 처음보다 {abs(improvement):.1f}% 느려졌습니다.")


def show_graph():
    """메뉴 4: 선택한 종목의 기록 변화 그래프를 그립니다."""
    all_records = storage.load_records()
    if len(all_records) == 0:
        print("\n저장된 기록이 없습니다. 먼저 1번 메뉴로 기록을 입력하세요.")
        return

    event = choose_event(records.get_events(all_records))
    if event is None:
        return

    event_records = records.filter_by_event(all_records, event)
    result = prediction.predict_next(event_records)  # 3개 미만이면 None
    path = plotting.draw_graph(event, event_records, result)
    print(f"\n그래프를 저장했습니다: {path}")


def show_prediction():
    """메뉴 5: 선택한 종목의 다음 기록을 예측합니다."""
    all_records = storage.load_records()
    if len(all_records) == 0:
        print("\n저장된 기록이 없습니다. 먼저 1번 메뉴로 기록을 입력하세요.")
        return

    event = choose_event(records.get_events(all_records))
    if event is None:
        return

    event_records = records.filter_by_event(all_records, event)
    result = prediction.predict_next(event_records)

    print(f"\n종목: {event}")
    if result is None:
        print(f"기록이 {MIN_RECORDS_FOR_PREDICTION}개 이상 있어야 예측할 수 있습니다. "
              f"(현재 {len(event_records)}개)")
        return

    predicted, slope, _ = result
    last = event_records[-1]["record_sec"]
    print(f"예상 다음 기록: 약 {seconds_to_time(predicted)}")

    if slope < 0:
        print("추세: 기록이 점점 줄고 있습니다. (빨라지는 중)")
    elif slope > 0:
        print("추세: 기록이 점점 늘고 있습니다. (느려지는 중)")
    else:
        print("추세: 기록이 거의 일정합니다.")

    difference = last - predicted
    if difference > 0:
        print(f"최근 기록보다 약 {int(round(difference))}초 단축하는 것이 목표입니다.")
    else:
        print("최근 기록을 유지하는 것을 목표로 삼아 보세요.")


# ---------------------------------------------------------------
# 프로그램의 시작점
# ---------------------------------------------------------------
def run():
    """메뉴를 반복해서 보여주고, 0번을 고르면 종료합니다."""
    storage.ensure_data_file()

    try:
        while True:
            show_menu()
            choice = input("선택 >> ").strip()

            if choice == "1":
                input_record()
            elif choice == "2":
                show_records()
            elif choice == "3":
                show_stats()
            elif choice == "4":
                show_graph()
            elif choice == "5":
                show_prediction()
            elif choice == "0":
                print("프로그램을 종료합니다. 다음 기록을 응원합니다!")
                break
            else:
                print("[오류] 0~5 사이의 번호를 입력하세요.")
    except (KeyboardInterrupt, EOFError):
        print("\n프로그램을 종료합니다.")
