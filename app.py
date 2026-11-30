"""MathOdyssey - 중등에서 심화 대학 수학까지 연결하는 인터랙티브 학습 웹 앱."""

from __future__ import annotations

import streamlit as st

from math_odyssey.curriculum import DIAGNOSTIC_QUESTIONS, MODULES, STAGE_DESCRIPTIONS, STAGES
from math_odyssey.db import (
    authenticate_user,
    delete_wrong_note,
    init_db,
    load_user_progress,
    register_user,
    reset_user_progress,
    save_diagnostic_result,
    save_solved_question,
    upsert_wrong_note,
)
from math_odyssey.engine import (
    analyze_wrong_answer,
    build_study_recommendations,
    calculate_stage_progress,
    evaluate_diagnostic,
    get_dependents,
    get_module_mastery,
    get_modules_by_stage,
    get_prerequisite_chain,
)
from math_odyssey.labs import render_math_lab
from math_odyssey.visuals import build_knowledge_graph_svg

st.set_page_config(
    page_title="MathOdyssey - 수학의 순차적 정복",
    page_icon="📐",
    layout="wide",
)

VIEWS = [
    "🗺️ 로드맵 & 홈",
    "🎯 스마트 진단 평가",
    "✏️ 학습실",
    "🕸️ 지식 그래프",
    "🤖 AI 튜터 & 오답 노트",
]


@st.cache_resource
def ensure_database() -> None:
    """Initialize SQLite schema once per Streamlit server process."""
    init_db()


def init_state() -> None:
    """Initialize Streamlit session state keys cleanly."""
    defaults = {
        "user": None,
        "current_view": VIEWS[0],
        "selected_stage": STAGES[0],
        "current_module_id": "elem_mixed_ops",
        "return_stack": [],
        "solved_ids": set(),
        "challenge_solved_ids": set(),
        "wrong_notes": [],
        "diagnostic_result": None,
        "progress": {stage: 0.0 for stage in STAGES},
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v


def apply_user_session(user: dict) -> None:
    """Load persisted progress from SQLite when a user signs in."""
    data = load_user_progress(user["id"])
    st.session_state.user = user
    st.session_state.solved_ids = data["solved_ids"]
    st.session_state.challenge_solved_ids = data["challenge_solved_ids"]
    st.session_state.wrong_notes = data["wrong_notes"]
    st.session_state.diagnostic_result = data["diagnostic_result"]
    st.session_state.return_stack = []
    refresh_progress()


def logout_user() -> None:
    """Sign out and clear in-memory session progress."""
    st.session_state.user = None
    st.session_state.solved_ids = set()
    st.session_state.challenge_solved_ids = set()
    st.session_state.wrong_notes = []
    st.session_state.diagnostic_result = None
    st.session_state.return_stack = []
    refresh_progress()


def refresh_progress() -> None:
    """Recompute per-stage progress from solved problem IDs."""
    st.session_state.progress = calculate_stage_progress(
        st.session_state.solved_ids,
        st.session_state.challenge_solved_ids,
    )


def navigate_to_module(module_id: str, push_return: bool = False) -> None:
    """Jump to a target module in the Learning Studio."""
    if push_return and st.session_state.current_module_id != module_id:
        st.session_state.return_stack.append(st.session_state.current_module_id)
    st.session_state.current_module_id = module_id
    st.session_state.selected_stage = MODULES[module_id]["stage"]
    st.session_state.current_view = "✏️ 학습실"
    st.rerun()


def record_solved(question_id: str, is_challenge: bool = False) -> None:
    """Record a solved question in session state and SQLite (if logged in)."""
    if is_challenge:
        st.session_state.challenge_solved_ids.add(question_id)
    else:
        st.session_state.solved_ids.add(question_id)
    if st.session_state.user:
        save_solved_question(st.session_state.user["id"], question_id, is_challenge=is_challenge)
    refresh_progress()


def record_wrong_note(note: dict) -> None:
    """Add or update a wrong-answer entry and persist to SQLite if logged in."""
    existing = [n for n in st.session_state.wrong_notes if n["question_id"] != note["question_id"]]
    existing.append(note)
    st.session_state.wrong_notes = existing
    if st.session_state.user:
        upsert_wrong_note(st.session_state.user["id"], note)


def remove_wrong_note(question_id: str) -> None:
    """Delete a wrong-answer entry from session state and SQLite."""
    st.session_state.wrong_notes = [
        n for n in st.session_state.wrong_notes if n["question_id"] != question_id
    ]
    if st.session_state.user:
        delete_wrong_note(st.session_state.user["id"], question_id)


def record_diagnostic(result: dict) -> None:
    """Store diagnostic result in session state and SQLite if logged in."""
    st.session_state.diagnostic_result = result
    if st.session_state.user:
        save_diagnostic_result(st.session_state.user["id"], result)


def inject_styles() -> None:
    """Apply subtle custom styling for cards and badges."""
    st.markdown(
        """
        <style>
        .odyssey-hero {
            padding: 1.4rem 1.8rem;
            border-radius: 14px;
            background: linear-gradient(135deg, #1E293B 0%, #0F172A 100%);
            border: 1px solid #334155;
            margin-bottom: 1.2rem;
            color: #F8FAFC;
        }
        .odyssey-pill {
            display: inline-block;
            padding: 0.2rem 0.65rem;
            border-radius: 999px;
            font-size: 0.8rem;
            font-weight: 600;
            background: #1D4ED8;
            color: #EFF6FF;
            margin-right: 0.4rem;
        }
        .odyssey-card {
            padding: 1rem 1.2rem;
            border-radius: 12px;
            border: 1px solid rgba(148, 163, 184, 0.25);
            margin-bottom: 0.8rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_account_box() -> None:
    """Render sidebar login / registration controls for persistent SQLite progress."""
    user = st.session_state.user
    if user:
        st.sidebar.success(f"🟢 **{user['username']}**님 (DB 자동 저장)")
        c1, c2 = st.sidebar.columns(2)
        if c1.button("로그아웃", width="stretch"):
            logout_user()
            st.rerun()
        if c2.button("진도 초기화", width="stretch"):
            reset_user_progress(user["id"])
            apply_user_session(user)
            st.rerun()
        return

    st.sidebar.info("🟡 게스트 모드 (로그인 시 진도 저장)")
    with st.sidebar.expander("🔐 로그인 / 회원가입", expanded=False):
        tab_login, tab_reg = st.tabs(["로그인", "회원가입"])
        with tab_login:
            with st.form("login_form"):
                u_in = st.text_input("아이디", key="login_user")
                p_in = st.text_input("비밀번호", type="password", key="login_pw")
                if st.form_submit_button("로그인", width="stretch"):
                    authed = authenticate_user(u_in, p_in)
                    if authed:
                        apply_user_session(authed)
                        st.rerun()
                    else:
                        st.error("아이디 또는 비밀번호가 올바르지 않습니다.")
        with tab_reg:
            with st.form("register_form"):
                u_new = st.text_input("새 아이디 (2자 이상)", key="reg_user")
                p_new = st.text_input("비밀번호 (4자 이상)", type="password", key="reg_pw")
                if st.form_submit_button("가입 및 로그인", width="stretch"):
                    ok, msg, created = register_user(u_new, p_new)
                    if ok and created:
                        apply_user_session(created)
                        st.rerun()
                    else:
                        st.error(msg)


def render_sidebar() -> None:
    """Render sidebar navigation, roadmap stage selector, and live progress bars."""
    st.sidebar.title("🚀 MathOdyssey")
    st.sidebar.caption("초등 4~6학년부터 심화 대학 수학까지")
    render_account_box()
    st.sidebar.markdown("---")

    wrong_count = len(st.session_state.wrong_notes)
    view_labels = [
        f"{v} ({wrong_count})" if v == "🤖 AI 튜터 & 오답 노트" and wrong_count > 0 else v
        for v in VIEWS
    ]
    current_idx = VIEWS.index(st.session_state.current_view)
    picked_label = st.sidebar.radio("메뉴 이동", view_labels, index=current_idx)
    picked_view = VIEWS[view_labels.index(picked_label)]
    if picked_view != st.session_state.current_view:
        st.session_state.current_view = picked_view
        st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.header("🗺️ 학습 로드맵")
    stage_idx = STAGES.index(st.session_state.selected_stage)
    picked_stage = st.sidebar.selectbox("단계를 선택하세요", STAGES, index=stage_idx)
    if picked_stage != st.session_state.selected_stage:
        st.session_state.selected_stage = picked_stage
        first_mod = get_modules_by_stage(picked_stage)[0]["id"]
        st.session_state.current_module_id = first_mod

    stage_mods = get_modules_by_stage(st.session_state.selected_stage)
    mod_ids = [m["id"] for m in stage_mods]
    cur_id = st.session_state.current_module_id
    mod_idx = mod_ids.index(cur_id) if cur_id in mod_ids else 0
    picked_mod_title = st.sidebar.selectbox(
        "모듈 바로가기",
        [m["title"] for m in stage_mods],
        index=mod_idx,
    )
    picked_mod_id = stage_mods[[m["title"] for m in stage_mods].index(picked_mod_title)]["id"]
    if st.sidebar.button("📖 선택한 모듈 학습하기", width="stretch"):
        navigate_to_module(picked_mod_id)

    st.sidebar.markdown("---")
    st.sidebar.subheader("📊 나의 학습 진도")
    for stage, val in st.session_state.progress.items():
        pct = int(round(val * 100))
        st.sidebar.text(f"{stage} ({pct}%)")
        st.sidebar.progress(min(1.0, max(0.0, float(val))))


def render_home_view() -> None:
    """Render Stage roadmap, overall mastery metrics, and quick actions."""
    st.markdown(
        """
        <div class="odyssey-hero">
            <h1 style="margin:0 0 0.4rem 0;">🚀 MathOdyssey: 수학의 순차적 정복</h1>
            <p style="margin:0;color:#CBD5E1;">
                초등 4~6학년부터 심화 대학 수학까지 이어지는 5단계 로드맵, 스마트 진단 평가,
                지식 그래프 기반 '개념 뿌리뽑기', 그리고 AI 튜터 오답 노트를 통해 기초부터 심화까지 막힘없이 탐험하세요.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    total_mastery = sum(
        get_module_mastery(mid, st.session_state.solved_ids, st.session_state.challenge_solved_ids)
        for mid in MODULES
    ) / len(MODULES)
    solved_total = len(st.session_state.solved_ids) + len(st.session_state.challenge_solved_ids)
    total_problems = sum(len(m["practice"]) + 1 for m in MODULES.values())

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("전체 로드맵 숙달도", f"{int(round(total_mastery * 100))}%")
    c2.metric("해결한 문제", f"{solved_total} / {total_problems}")
    c3.metric("오답 노트", f"{len(st.session_state.wrong_notes)}건")
    diag_stage = (
        st.session_state.diagnostic_result["recommended_stage"]
        if st.session_state.diagnostic_result
        else "미실시"
    )
    c4.metric("진단 추천 단계", diag_stage)

    cta1, cta2, cta3 = st.columns(3)
    if cta1.button("🎯 스마트 진단 평가 시작하기", type="primary", width="stretch"):
        st.session_state.current_view = "🎯 스마트 진단 평가"
        st.rerun()
    if cta2.button("🕸️ 지식 그래프 전체 보기", width="stretch"):
        st.session_state.current_view = "🕸️ 지식 그래프"
        st.rerun()
    if cta3.button("🤖 AI 튜터 & 오답 노트", width="stretch"):
        st.session_state.current_view = "🤖 AI 튜터 & 오답 노트"
        st.rerun()

    st.markdown("---")
    selected_stage = st.session_state.selected_stage
    st.header(f"📌 현재 단계: {selected_stage}")
    st.caption(STAGE_DESCRIPTIONS[selected_stage])

    for i, mod in enumerate(get_modules_by_stage(selected_stage)):
        mastery = get_module_mastery(
            mod["id"], st.session_state.solved_ids, st.session_state.challenge_solved_ids
        )
        prereq_titles = [MODULES[p]["title"] for p in mod["prerequisites"] if p in MODULES]
        prereq_text = ", ".join(prereq_titles) if prereq_titles else "기초 입문 (선행 개념 없음)"
        col1, col2, col3 = st.columns([3.5, 1.5, 1])
        with col1:
            st.markdown(f"**{mod['title']}** `{mod['category']}`")
            st.caption(f"{mod['summary']}  |  선행 개념: {prereq_text}")
        with col2:
            st.progress(mastery, text=f"숙달도 {int(round(mastery * 100))}%")
        with col3:
            if st.button("학습하기", key=f"home_{selected_stage}_{i}", width="stretch"):
                navigate_to_module(mod["id"])


def render_diagnostic_view() -> None:
    """Render the Smart Diagnostic Assessment view."""
    st.title("🎯 스마트 진단 평가")
    st.markdown(
        f"초등 4~6학년 수학부터 심화 대학 수학까지 **{len(DIAGNOSTIC_QUESTIONS)}개의 핵심 문항**을 통해 현재 실력을 진단하고 가장 알맞은 시작 단계를 추천합니다."
    )

    with st.form("diagnostic_form"):
        answers: dict[str, int] = {}
        for idx, q in enumerate(DIAGNOSTIC_QUESTIONS, start=1):
            st.markdown(f"**Q{idx}.** {q['question']}")
            choice = st.radio(
                f"Q{idx} 선택지",
                q["options"],
                index=None,
                key=f"diag_radio_{q['id']}",
                label_visibility="collapsed",
            )
            if choice is not None:
                answers[q["id"]] = q["options"].index(choice)
            st.markdown("---")
        submitted = st.form_submit_button("진단 결과 분석하기", type="primary")

    if submitted:
        if len(answers) < len(DIAGNOSTIC_QUESTIONS):
            st.warning("모든 문항에 답안을 선택해 주세요.")
        else:
            result = evaluate_diagnostic(answers)
            record_diagnostic(result)
            # Log incorrect diagnostic items into AI Tutor wrong notes automatically
            for item in result["details"]:
                if not item["is_correct"]:
                    q = item["question"]
                    note = analyze_wrong_answer(q["module_id"], q, item["chosen_index"])
                    record_wrong_note(note)
            st.success("진단 평가 분석이 완료되었습니다!")

    result = st.session_state.diagnostic_result
    if result:
        st.subheader("📋 진단 평가 리포트")
        m1, m2, m3 = st.columns(3)
        m1.metric("총점", f"{result['total_correct']} / {result['total_questions']}")
        m2.metric("추천 시작 단계", result["recommended_stage"])
        rec_mod = MODULES[result["recommended_module_id"]]
        m3.metric("추천 첫 모듈", rec_mod["title"])

        cols = st.columns(len(STAGES))
        for col, stage in zip(cols, STAGES):
            sc = result["stage_scores"][stage]
            col.metric(stage, f"{sc['correct']} / {sc['total']}")

        if result["weak_modules"]:
            weak_names = [f"{MODULES[w]['stage']} · {MODULES[w]['title']}" for w in result["weak_modules"] if w in MODULES]
            st.info(f"보완이 필요한 개념: {', '.join(weak_names)} (AI 튜터 오답 노트에 자동 등록되었습니다)")

        if st.button(f"🚀 '{rec_mod['title']}'(으)로 바로 학습 시작하기", type="primary"):
            navigate_to_module(rec_mod["id"])


def render_learning_studio() -> None:
    """Render the 4-tier Learning Studio with Knowledge Graph Root-Cause Drilling."""
    mod_id = st.session_state.current_module_id
    mod = MODULES[mod_id]

    # Return breadcrumb if user drilled down via 뿌리뽑기
    if st.session_state.return_stack:
        prev_id = st.session_state.return_stack[-1]
        prev_title = MODULES[prev_id]["title"]
        if st.button(f"⬅️ 원래 모듈 '{prev_title}'(으)로 돌아가기"):
            target = st.session_state.return_stack.pop()
            st.session_state.current_module_id = target
            st.session_state.selected_stage = MODULES[target]["stage"]
            st.rerun()

    mastery = get_module_mastery(
        mod_id, st.session_state.solved_ids, st.session_state.challenge_solved_ids
    )
    st.markdown(
        f"<span class='odyssey-pill'>{mod['stage']}</span>"
        f"<span class='odyssey-pill' style='background:#0F766E;'>{mod['category']}</span>",
        unsafe_allow_html=True,
    )
    st.title(f"✏️ 학습실: {mod['title']}")
    st.progress(mastery, text=f"모듈 숙달도 {int(round(mastery * 100))}%")

    # 개념 '뿌리뽑기' (Knowledge Graph) navigation panel
    prereqs = mod.get("prerequisites", [])
    chain = get_prerequisite_chain(mod_id)
    dependents = get_dependents(mod_id)

    with st.expander("🌱 개념 '뿌리뽑기' (이해가 막히면 기초 개념으로 즉시 이동)", expanded=bool(prereqs)):
        if not chain:
            st.success("이 모듈은 기초 출발점입니다! 차근차근 개념을 익혀 보세요.")
        else:
            st.write("현재 개념의 토대가 되는 하위 개념입니다. 흔들리는 개념을 클릭하면 즉시 복습할 수 있습니다:")
            btn_cols = st.columns(min(4, len(chain)))
            for idx, pid in enumerate(chain):
                pmod = MODULES[pid]
                tag = "직접 선행" if pid in prereqs else "기초 토대"
                if btn_cols[idx % len(btn_cols)].button(
                    f"🌱 {pmod['title']} ({tag})",
                    key=f"root_{mod_id}_{pid}",
                    width="stretch",
                ):
                    navigate_to_module(pid, push_return=True)

        if dependents:
            st.markdown("**➡️ 이 개념이 이어지는 다음 심화 개념:**")
            dep_cols = st.columns(min(4, len(dependents)))
            for idx, did in enumerate(dependents):
                dmod = MODULES[did]
                if dep_cols[idx % len(dep_cols)].button(
                    f"➡️ {dmod['title']}",
                    key=f"dep_{mod_id}_{did}",
                    width="stretch",
                ):
                    navigate_to_module(did)

    # 4-Tier Step-by-Step Problem Bank
    tab1, tab2, tab3, tab4 = st.tabs(
        ["1️⃣ 개념 학습 & 실험실", "2️⃣ 예제 풀이", "3️⃣ 응용 문제", "4️⃣ 심화 및 증명"]
    )

    with tab1:
        st.markdown(mod["concept_md"])
        st.markdown("#### 📐 핵심 공식")
        for formula in mod["key_formulas"]:
            st.latex(formula)
        st.markdown("---")
        render_math_lab(mod["lab_type"], key_prefix=mod_id)

    with tab2:
        ex = mod["example"]
        st.subheader("📝 대표 예제")
        st.info(ex["problem"])
        with st.expander("단계별 풀이 보기", expanded=True):
            for step in ex["steps"]:
                st.markdown(step)
            st.success(f"정답: {ex['answer']}")

    with tab3:
        st.subheader("🧩 응용 문제 은행")
        for idx, q in enumerate(mod["practice"], start=1):
            is_solved = q["id"] in st.session_state.solved_ids
            status_badge = "✅ 완료" if is_solved else "⬜ 미완료"
            st.markdown(f"#### 문제 {idx} ({status_badge})")
            st.markdown(q["question"])
            choice = st.radio(
                f"문제 {idx} 보기",
                q["options"],
                index=None,
                key=f"prac_{q['id']}",
                label_visibility="collapsed",
            )
            if st.button("정답 제출", key=f"submit_{q['id']}"):
                if choice is None:
                    st.warning("보기를 선택해 주세요.")
                else:
                    chosen_idx = q["options"].index(choice)
                    if chosen_idx == q["answer_index"]:
                        record_solved(q["id"], is_challenge=False)
                        st.success(f"정답입니다! {q['explanation']}")
                        if get_module_mastery(mod_id, st.session_state.solved_ids, st.session_state.challenge_solved_ids) >= 1.0:
                            st.balloons()
                    else:
                        note = analyze_wrong_answer(mod_id, q, chosen_idx)
                        record_wrong_note(note)
                        st.error("오답입니다. AI 튜터가 원인을 분석하여 오답 노트에 기록했습니다.")
                        st.warning(f"**🤖 AI 튜터 진단:** {note['reason']}")
                        weak_id = note["weak_concept_id"]
                        if weak_id != mod_id and weak_id in MODULES:
                            st.info(f"추천 선행 개념: **{note['weak_concept_title']}**")
                            if st.button(
                                f"🌱 '{MODULES[weak_id]['title']}' 뿌리뽑기하러 가기",
                                key=f"jump_weak_{q['id']}",
                            ):
                                navigate_to_module(weak_id, push_return=True)
            st.markdown("---")

    with tab4:
        ch = mod["challenge"]
        ch_done = mod_id in st.session_state.challenge_solved_ids
        st.subheader(f"🏆 심화 및 증명: {ch['title']} ({'✅ 정복' if ch_done else '도전 중'})")
        with st.expander("핵심 증명 과정 탐구", expanded=True):
            for step in ch["proof_steps"]:
                st.markdown(f"- {step}")
        st.markdown("#### 심화 확인 문제")
        st.markdown(ch["question"])
        ch_choice = st.radio(
            "심화 보기",
            ch["options"],
            index=None,
            key=f"chal_{mod_id}",
            label_visibility="collapsed",
        )
        if st.button("심화 정답 제출", key=f"submit_chal_{mod_id}", type="primary"):
            if ch_choice is None:
                st.warning("보기를 선택해 주세요.")
            else:
                chosen_idx = ch["options"].index(ch_choice)
                if chosen_idx == ch["answer_index"]:
                    record_solved(mod_id, is_challenge=True)
                    st.balloons()
                    st.success(f"훌륭합니다! 심화 증명 문제까지 정복했습니다. {ch['explanation']}")
                else:
                    note = analyze_wrong_answer(mod_id, ch, chosen_idx)
                    record_wrong_note(note)
                    st.error("아쉽습니다! 오답 노트에 기록되었습니다.")
                    st.warning(f"**🤖 AI 튜터 진단:** {note['reason']}")


def render_knowledge_graph_view() -> None:
    """Render the interactive Knowledge Graph overview and node explorer."""
    st.title("🕸️ 수학 지식 그래프 (Knowledge Graph)")
    st.markdown(
        "초등 4~6학년 기초부터 심화 대학 수학까지 개념들이 어떻게 연결되는지 한눈에 확인하세요. "
        "학습 중 막히는 개념이 있으면 화살표를 거슬러 올라가 기초를 다질 수 있습니다."
    )
    weak_ids = {n["weak_concept_id"] for n in st.session_state.wrong_notes}
    svg = build_knowledge_graph_svg(
        st.session_state.solved_ids,
        st.session_state.challenge_solved_ids,
        current_module_id=st.session_state.current_module_id,
        weak_ids=weak_ids,
    )
    st.markdown(svg, unsafe_allow_html=True)
    st.caption("범례: 🔵 현재 선택 모듈 | 🟢 100% 완료 | 🟡 진행 중 | 🔴 오답 보완 필요")

    st.markdown("---")
    all_ids = list(MODULES.keys())
    labels = [f"{MODULES[m]['stage']} · {MODULES[m]['title']}" for m in all_ids]
    cur_idx = all_ids.index(st.session_state.current_module_id)
    picked_label = st.selectbox("노드 상세 탐색", labels, index=cur_idx)
    picked_id = all_ids[labels.index(picked_label)]
    pmod = MODULES[picked_id]

    col1, col2 = st.columns([2, 1])
    with col1:
        st.markdown(f"**요약:** {pmod['summary']}")
        chain = [MODULES[c]["title"] for c in get_prerequisite_chain(picked_id)]
        deps = [MODULES[d]["title"] for d in get_dependents(picked_id)]
        st.write(f"- **기초 선행 개념 체인:** {' → '.join(chain) if chain else '없음 (출발점)'}")
        st.write(f"- **연결되는 후속 개념:** {', '.join(deps) if deps else '최종 심화 단계'}")
    with col2:
        if st.button("✏️ 이 모듈 학습실로 이동", type="primary", width="stretch"):
            navigate_to_module(picked_id)


def render_ai_tutor_view() -> None:
    """Render AI Tutor diagnostic insights, personalized study plan, and wrong-answer notes."""
    st.title("🤖 AI 튜터 & 스마트 오답 노트")

    recs = build_study_recommendations(
        st.session_state.wrong_notes,
        st.session_state.solved_ids,
        st.session_state.challenge_solved_ids,
    )
    st.subheader("🧭 AI 튜터 맞춤 학습 처방")
    if recs:
        cols = st.columns(min(2, len(recs)))
        for idx, rec in enumerate(recs):
            with cols[idx % len(cols)]:
                st.info(f"**{rec['title']}**\n\n{rec['reason']}")
                if st.button(f"📖 '{MODULES[rec['module_id']]['title']}' 바로 학습", key=f"rec_{rec['module_id']}"):
                    navigate_to_module(rec["module_id"])

    st.markdown("---")
    st.subheader(f"📒 오답 노트 ({len(st.session_state.wrong_notes)}건)")
    if not st.session_state.wrong_notes:
        st.success("현재 기록된 오답이 없습니다! 진단 평가나 학습실 문제에 도전해 보세요.")
        return

    for idx, note in enumerate(reversed(st.session_state.wrong_notes)):
        with st.container(border=True):
            st.markdown(f"**[{note['stage']} · {note['module_title']}]** {note['question_text']}")
            c1, c2 = st.columns(2)
            c1.error(f"내 답안: {note['chosen_option']}")
            c2.success(f"정답: {note['correct_option']}")
            st.warning(f"**🤖 오답 원인 분석:** {note['reason']}")
            st.caption(f"정석 해설: {note['explanation']}")

            b1, b2, b3 = st.columns(3)
            weak_id = note["weak_concept_id"]
            if weak_id in MODULES and b1.button(
                f"🌱 '{MODULES[weak_id]['title']}' 뿌리뽑기",
                key=f"note_root_{idx}_{note['question_id']}",
                width="stretch",
            ):
                navigate_to_module(weak_id, push_return=True)
            if b2.button(
                "✏️ 원래 문제 모듈로 이동",
                key=f"note_orig_{idx}_{note['question_id']}",
                width="stretch",
            ):
                navigate_to_module(note["module_id"])
            if b3.button(
                "✅ 복습 완료 (목록에서 제거)",
                key=f"note_del_{idx}_{note['question_id']}",
                width="stretch",
            ):
                remove_wrong_note(note["question_id"])
                st.rerun()


def main() -> None:
    ensure_database()
    init_state()
    refresh_progress()
    inject_styles()
    render_sidebar()

    view = st.session_state.current_view
    if view == "🗺️ 로드맵 & 홈":
        render_home_view()
    elif view == "🎯 스마트 진단 평가":
        render_diagnostic_view()
    elif view == "✏️ 학습실":
        render_learning_studio()
    elif view == "🕸️ 지식 그래프":
        render_knowledge_graph_view()
    elif view == "🤖 AI 튜터 & 오답 노트":
        render_ai_tutor_view()


if __name__ == "__main__":
    main()
