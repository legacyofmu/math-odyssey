# 📱 [앱 기획안] MathOdyssey

## 1. 커리큘럼 구조 (로드맵)
*   **Stage 1: 중등 수학** (대수 기초, 도형, 함수, 확률과 통계)
*   **Stage 2: 고등 수학** (수학I/II, 미적분, 기하, 확률과 통계)
*   **Stage 3: 대학 기초 수학** (대학미적분학, 선형대수학, 공업수학)
*   **Stage 4: 심화 대학 수학** (미분방정식, 복소함수론, 현대대수학 등)

## 2. 핵심 기능
1.  **스마트 진단 평가:** 사용자의 현재 실력을 테스트하여 적절한 학습 단계(중1~대학교 전공)부터 시작.
2.  **개념 '뿌리뽑기' (Knowledge Graph):** 학습 중 모르는 개념이 나오면, 그 개념의 기초가 되는 하위 개념으로 즉시 이동 (예: 미분을 하다가 극한 개념이 흔들리면 '극한' 코스로 연결).
3.  **단계별 문제 은행:** 개념 학습 -> 예제 풀이 -> 응용 문제 -> 심화 및 증명.
4.  **AI 튜터 (오답 노트):** 틀린 문제를 분석하고, 어느 개념에서 이해가 부족했는지 피드백 제공.

---

## 💻 [프로토타입 구현] 파이썬 (Streamlit) 기반 웹 앱

실제로 작동하는 앱의 뼈대를 만들어보겠습니다. 파이썬을 이용해 중등부터 대학 수학까지 선택하고 학습할 수 있는 간단한 웹 앱입니다.

### 1. 사전 준비 (설치 필요)
명령 프롬프트(터미널)에서 아래 라이브러리를 설치하세요:
```bash
pip install streamlit
```

### 2. 소스 코드 (`app.py`)
아래 코드를 복사하여 `app.py` 파일로 저장한 후, 터미널에서 `streamlit run app.py`를 실행하세요.

```python
import streamlit as st

# 페이지 설정
st.set_page_config(page_title="MathOdyssey - 수학의 순차적 정복", page_icon="📐", layout="wide")

# 세션 스테이트 초기화 (학습 진도 관리)
if "progress" not in st.session_state:
    st.session_state.progress = {
        "중등 수학": 0,
        "고등 수학": 0,
        "대학 기초 수학": 0,
        "심화 대학 수학": 0
    }

# 커리큘럼 데이터
curriculum = {
    "중등 수학": ["1. 문자와 식의 계산", "2. 일차함수와 그래프", "3. 피타고라스의 정리", "4. 삼각비의 기초"],
    "고등 수학": ["1. 함수의 극한과 연속", "2. 미분계수와 도함수", "3. 정적분의 활용", "4. 벡터와 평면운동"],
    "대학 기초 수학": ["1. 다변수 미적분학", "2. 행렬과 선형변환", "3. 고유값과 고유벡터", "4. 상미분방정식(ODE)"],
    "심화 대학 수학": ["1. 편미분방정식", "2. 복소해석학", "3. 추상대수학(군/환/체)", "4. 위상수학 개론"]
}

# UI 디자인
st.title("🚀 MathOdyssey: 중등에서 대학 수학까지")
st.markdown("체계적인 로드맵을 따라 기초부터 심화까지 수학의 세계를 탐험하세요.")

# 사이드바 - 학습 단계 선택
st.sidebar.header("🗺️ 학습 로드맵")
selected_stage = st.sidebar.selectbox("단계를 선택하세요", list(curriculum.keys()))

st.sidebar.markdown("---")
st.sidebar.subheader("📊 나의 학습 진도")
for stage, val in st.session_state.progress.items():
    st.sidebar.text(f"{stage}")
    st.sidebar.progress(val)

# 메인 화면
st.header(f"📌 현재 단계: {selected_stage}")

# 학습 모듈 표시
modules = curriculum[selected_stage]
st.subheader("📖 커리큘럼 목록")

for i, module in enumerate(modules):
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown(f"**{module}**")
    with col2:
        if st.button(f"학습하기", key=f"{selected_stage}_{i}"):
            st.session_state.current_module = module
            st.success(f"'{module}' 학습을 시작합니다!")

# 학습 콘텐츠 영역 (예시)
st.markdown("---")
if "current_module" in st.session_state:
    st.subheader(f"✏️ 학습실: {st.session_state.current_module}")
    st.info("여기에 개념 설명, 인터랙티브 그래프, 예제 문제가 표시됩니다.")
    
    # 예시 퀴즈
    st.markdown("#### 실력 확인 퀴즈")
    ans = st.radio("이 개념의 핵심 목적은 무엇인가요?", ["계산 속도 향상", "변화율과 누적량의 모델링", "도형의 넓이 구하기"])
    
    if st.button("정답 제출"):
        st.balloons()
        st.success("정답입니다! 다음 단계로 진행할 수 있습니다.")
        
        # 진도율 업데이트 (임의로 25퍼센트씩 증가)
        if st.session_state.progress[selected_stage] < 1.0:
            st.session_state.progress[selected_stage] += 0.25
else:
    st.info("왼쪽 로드맵에서 학습할 모듈의 '학습하기' 버튼을 눌러주세요.")

```

---

## 🚀 향후 앱 발전 방향 (Commercialization)

실제 상용화 가능한 앱으로 발전시키려면 다음 기술들이 추가되어야 합니다.

1.  **백엔드 및 데이터베이스 (Django / FastAPI + PostgreSQL):** 유저 정보, 진도율, 문제 은행 데이터 저장.
2.  **LaTeX 수학 수식렌더링:** $f(x) = \int_{a}^{b} x^2 dx$ 같은 복잡한 수식을 깨끗하게 표현 (현재 코드에도 적용 가능).
3.  **수학 렌더링 엔진 (GeoGebra API 등):** 기하학, 함수 그래프, 벡터 등을 시각적으로 직접 조작하며 배울 수 있는 기능.
4.  **AI 수식 풀이 연동 (OpenAI API / Symbolab API):** 사용자가 풀이 과정을 사진으로 찍어 올리면 AI가 어느 줄에서 틀렸는지 찾아주는 기능.