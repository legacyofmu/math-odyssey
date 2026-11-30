# 🚀 MathOdyssey

**MathOdyssey**는 초등 4~6학년 기초부터 중등·고등·대학 기초·심화 대학 수학까지 체계적으로 연결하여 학습할 수 있는 **Streamlit + SQLite 기반 인터랙티브 수학 학습 웹 앱**입니다.

## ✨ 주요 기능

1. **5단계 커리큘럼 로드맵 (`🗺️ 로드맵 & 홈`)**
   - **초등 수학 (4~6학년)**: 혼합계산과 약수·배수, 분수와 소수의 사칙연산, 다각형의 넓이와 원의 성질, 비와 비율·비례식
   - **중등 수학**: 문자와 식의 계산, 일차함수와 그래프, 피타고라스의 정리, 삼각비의 기초, 확률과 통계의 기초
   - **고등 수학**: 함수의 극한과 연속, 미분계수와 도함수, 정적분의 활용, 벡터와 평면운동, 확률분포와 통계적 추정
   - **대학 기초 수학**: 다변수 미적분학, 행렬과 선형변환, 고유값과 고유벡터, 상미분방정식(ODE)
   - **심화 대학 수학**: 편미분방정식, 복소해석학, 추상대수학(군/환/체), 위상수학 개론
2. **스마트 진단 평가 (`🎯 스마트 진단 평가`)**
   - 10개의 단계별 핵심 문항을 통해 현재 실력을 진단하고 최적의 시작 단계 및 첫 모듈을 추천합니다.
3. **개념 '뿌리뽑기' & 지식 그래프 (`🕸️ 지식 그래프`)**
   - 모든 모듈이 선행 개념 DAG(방향 비순환 그래프)로 연결되어 있어, 학습 중 막히면 토대가 되는 하위 개념으로 즉시 이동하고 다시 원래 모듈로 복귀할 수 있습니다.
4. **4단계 문제 은행 & 인터랙티브 수학 실험실 (`✏️ 학습실`)**
   - **1️⃣ 개념 학습 & 실험실**: LaTeX 수식과 슬라이더 기반 실시간 그래프·SVG 도형 실험실
   - **2️⃣ 예제 풀이**: 단계별 해설 확인
   - **3️⃣ 응용 문제**: 즉시 채점 및 선택지별 오개념 진단
   - **4️⃣ 심화 및 증명**: 핵심 증명 과정 탐구 및 심화 확인 문제
5. **AI 튜터 & 스마트 오답 노트 (`🤖 AI 튜터 & 오답 노트`)**
   - 틀린 문제의 오답 원인을 분석하고, 부족한 선행 개념을 연결해 주며, 맞춤형 복습 처방을 제공합니다.
6. **학습자 계정 & SQLite 영속 저장 (`👤 학습자 계정`)**
   - 로그인 없이 게스트 모드로 바로 체험하거나, 사이드바에서 회원가입/로그인 시 진도율·오답 노트·진단 평가 결과가 SQLite DB(`data/mathodyssey.db`)에 자동 저장됩니다.

---

## 🛠️ 로컬 설치 및 실행

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🐳 Synology NAS (Container Manager / Docker) 배포

1. 프로젝트 폴더를 NAS 공유 폴더(예: `/volume1/docker/math-odyssey`)에 복사합니다.
2. DSM **Container Manager → 프로젝트 → 생성**에서 경로를 선택하고 포함된 [docker-compose.yml](file:///D:/programming/ai/gemini/math-odyssey/docker-compose.yml)로 빌드·실행합니다.
   - 학습 기록 DB는 호스트의 `./data` 폴더(`/app/data/mathodyssey.db`)에 영구 저장됩니다.
3. 외부 HTTPS 도메인 연결 시 **DSM 제어판 → 로그인 포털 → 고급 → 역방향 프록시**에서 Streamlit 포트(`8501`)로 연결한 뒤, **사용자 지정 머리글 → 생성 → WebSocket**을 반드시 추가하세요.

## 🧪 테스트 실행

```bash
python -m unittest discover -s tests -v
```

## 📁 프로젝트 구조

```text
math-odyssey/
├── app.py                     # Streamlit 메인 앱, 계정 UI, 페이지 라우팅
├── Dockerfile                 # Synology NAS / Docker 컨테이너 빌드 파일
├── docker-compose.yml         # NAS 영속 볼륨(./data) 포함 Compose 설정
├── requirements.txt           # 의존성 (streamlit)
├── README.md                  # 실행 및 NAS 배포 안내
├── math_odyssey/
│   ├── __init__.py
│   ├── curriculum.py          # 4단계 18개 모듈 커리큘럼, 진단평가, 4단계 문제 은행
│   ├── db.py                  # SQLite 인증(PBKDF2) 및 학습 기록 영속 저장 계층
│   ├── engine.py              # 지식 그래프 탐색, 진단 평가, AI 튜터 분석, 수치 연산
│   ├── labs.py                # 모듈별 인터랙티브 수학 실험실 UI
│   └── visuals.py             # 지식 그래프 및 기하/행렬/복소평면/위상 SVG 시각화
└── tests/
    ├── test_db.py             # SQLite 인증·진도·오답노트 영속성 단위 테스트
    └── test_engine.py         # 커리큘럼 무결성 및 핵심 엔진 단위 테스트
```
