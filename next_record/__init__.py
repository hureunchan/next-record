"""NEXT RECORD 패키지

운동 기록을 저장하고, 통계와 그래프로 변화를 확인하며,
다음 운동 기록을 예측하는 프로그램입니다.

모듈 구성
- config.py     : 파일 경로, 상수 모음
- utils.py      : 시간 변환, 날짜 검증 등 작은 도구 함수
- storage.py    : CSV 파일 저장 / 불러오기
- records.py    : 기록 정렬, 종목 목록 등 리스트 다루기
- analysis.py   : pandas 를 이용한 통계 분석
- prediction.py : numpy 를 이용한 다음 기록 예측
- plotting.py   : matplotlib 그래프
- menu.py       : 메뉴 화면과 프로그램 흐름
"""

__version__ = "1.0.0"
