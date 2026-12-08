# NEXT RECORD

운동 기록 분석을 통한 개인 운동 능력 변화 및 다음 운동 기록 예측 프로그램
(파이썬기초실습 기말 프로젝트)

## 기능
1. 기록 입력 : 날짜 / 종목 / 기록(분:초)을 CSV 파일에 저장
2. 기록 조회 : 종목별 또는 전체 기록을 날짜순으로 출력
3. 통계 분석 : 평균, 최고 기록, 향상률 (pandas)
4. 그래프 보기 : 기록 변화 + 추세선 + 예측값 (matplotlib)
5. 다음 기록 예측 : 1차 추세선으로 다음 기록 계산 (numpy.polyfit)

## 폴더 구조
```
next-record/
├─ main.py              실행 파일
├─ requirements.txt     필요한 라이브러리
├─ README.md
├─ data/
│  ├─ records.csv       기록 저장 파일
│  └─ sample_records.csv  샘플 데이터 (복원용)
└─ next_record/         패키지
   ├─ __init__.py
   ├─ config.py   utils.py   storage.py   records.py
   └─ analysis.py   prediction.py   plotting.py   menu.py
```

## 실행 방법
```
pip install -r requirements.txt
python main.py
```
Google Colab 에서는 폴더를 올린 뒤 `%run main.py` 로 실행합니다.
(`!python main.py` 는 input() 이 동작하지 않습니다.)

## 입력 형식
- 날짜 : YYYY-MM-DD (그냥 Enter 를 누르면 오늘 날짜)
- 기록 : 분:초 (예: 29:50)
- 예측은 같은 종목 기록이 3개 이상일 때만 가능합니다.
