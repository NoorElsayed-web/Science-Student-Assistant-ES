import streamlit as st

from expert_engine import (
    KB,
    LESSON_META,
    LESSONS,
    QUESTIONS,
    RETRY,
    SIMPLE,
    STUDY_TIPS,
    check_answer,
    diagnose_gap,
    find_reason,
    get_exercise,
    get_outcome_feedback,
)
from illustrations import hero_svg, tip_icon_svg, topic_card_svg


st.set_page_config(
    page_title="Science Assistant | Physics & Chemistry Expert System",
    page_icon="🧪",
    layout="wide",
    initial_sidebar_state="collapsed",
)


# ====================================================================
#  SESSION STATE HELPERS
# ====================================================================
def init_state():
    defaults = {
        "page": "home",
        "lesson": "newton",
        "diag_submitted": False,
        "q1": "yes",
        "q2": "yes",
        "q3": "yes",
        "gap": None,
        "practice_stage": "medium",  # medium | hard | easy | retry | done
        "practice_score": 0,
        "practice_total": 0,
        "practice_outcome": None,
        "practice_history": [],
        "answer_input": "",
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def go_to(page: str, lesson: str | None = None):
    st.session_state.page = page
    if lesson is not None:
        st.session_state.lesson = lesson
        reset_lesson_state()


def reset_lesson_state():
    st.session_state.diag_submitted = False
    st.session_state.gap = None
    st.session_state.practice_stage = "medium"
    st.session_state.practice_score = 0
    st.session_state.practice_total = 0
    st.session_state.practice_outcome = None
    st.session_state.practice_history = []
    st.session_state.answer_input = ""


def submit_diagnostic():
    lesson = st.session_state.lesson
    q1 = st.session_state.q1
    q2 = st.session_state.q2
    q3 = st.session_state.q3
    _, gap = diagnose_gap(lesson, q1, q2, q3)
    st.session_state.gap = gap
    st.session_state.diag_submitted = True
    st.session_state.practice_stage = "medium"
    st.session_state.practice_score = 0
    st.session_state.practice_total = 0
    st.session_state.practice_outcome = None
    st.session_state.practice_history = []
    st.session_state.answer_input = ""


def submit_practice_answer():
    user_ans = st.session_state.get("answer_input", "").strip()
    if not user_ans:
        return

    lesson = st.session_state.lesson
    gap = st.session_state.gap
    stage = st.session_state.practice_stage

    if stage == "retry":
        question, accepted, solution = RETRY[(lesson, gap)]
    else:
        question, accepted = get_exercise(lesson, gap, stage)

    ok = check_answer(user_ans, accepted)
    st.session_state.practice_total += 1
    if ok:
        st.session_state.practice_score += 1

    entry = {
        "stage": stage.upper(),
        "question": question,
        "user_answer": user_ans,
        "correct": ok,
        "expected": accepted[0],
        "reason": None if ok else (
            f"Step-by-step solution: {solution}"
            if stage == "retry"
            else find_reason(lesson, gap, stage, user_ans)
        ),
        "simple": None if ok or stage == "retry" else SIMPLE[(lesson, gap)],
    }
    st.session_state.practice_history.append(entry)
    st.session_state.answer_input = ""

    # Mirror the exact adaptive transition flow from the original expert system
    if stage == "medium":
        if ok:
            st.session_state.practice_stage = "hard"
        else:
            st.session_state.practice_stage = "easy"
    elif stage == "hard":
        if ok:
            st.session_state.practice_outcome = "mastered"
            st.session_state.practice_stage = "done"
        else:
            st.session_state.practice_stage = "retry"
    elif stage == "easy":
        if ok:
            st.session_state.practice_outcome = "practice"
            st.session_state.practice_stage = "done"
        else:
            st.session_state.practice_stage = "retry"
    elif stage == "retry":
        prev_was_hard = any(h["stage"] == "HARD" for h in st.session_state.practice_history)
        if prev_was_hard:
            st.session_state.practice_outcome = "good"
        else:
            st.session_state.practice_outcome = "practice" if ok else "review"
        st.session_state.practice_stage = "done"


init_state()


# ====================================================================
#  GLOBAL CSS THEME (MATCHING REFERENCE DESIGN)
# ====================================================================
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', 'Segoe UI', sans-serif;
}

.stApp {
    background: radial-gradient(circle at 80% 35%, #EAF4FF 0%, #F4F9FF 48%, #F8FBFF 100%);
    color: #0F294A;
}

#MainMenu, footer, header[data-testid="stHeader"] {
    visibility: hidden;
    height: 0;
}

.block-container {
    max-width: 1180px;
    padding-top: 2rem;
    padding-bottom: 2.5rem;
}

/* Rounded white card styling for st.container(border=True) */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #DCEBFA !important;
    border-radius: 20px !important;
    box-shadow: 0 12px 30px rgba(15, 55, 110, 0.07);
    padding: 0.45rem 0.65rem;
}

/* Primary pill button */
div.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #1D63B8 0%, #17529E 100%);
    color: #FFFFFF;
    border: none;
    border-radius: 999px;
    padding: 0.72rem 1.9rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    box-shadow: 0 10px 20px rgba(29, 99, 184, 0.25);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

div.stButton > button[kind="primary"]:hover {
    transform: translateY(-1px);
    box-shadow: 0 12px 24px rgba(29, 99, 184, 0.34);
}

/* Secondary clean pill button */
div.stButton > button[kind="secondary"] {
    background: #FFFFFF;
    color: #0F294A;
    border: 1.5px solid #CBD5E1;
    border-radius: 999px;
    padding: 0.55rem 1.35rem;
    font-weight: 700;
}

div.stButton > button[kind="secondary"]:hover {
    border-color: #1D63B8;
    color: #1D63B8;
    background: #F0F7FF;
}

/* Radio styling */
div[data-testid="stRadio"] label {
    font-weight: 600;
    color: #1E3A5F;
}

/* Custom typography classes */
.brand-bar {
    display: flex;
    align-items: center;
    gap: 10px;
    font-weight: 800;
    font-size: 1.05rem;
    letter-spacing: 0.04em;
    color: #0F294A;
    margin-bottom: 0.4rem;
}

.hero-kicker {
    font-size: 3.1rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    color: #0E294B;
    line-height: 1.08;
    margin-bottom: 0.5rem;
}

.hero-sub {
    font-size: 1.85rem;
    font-weight: 700;
    color: #143760;
    margin-bottom: 0.85rem;
}

.hero-desc {
    font-size: 1.12rem;
    color: #3E5C7E;
    line-height: 1.6;
    margin-bottom: 1.6rem;
    max-width: 470px;
}

.page-title {
    font-size: 2.35rem;
    font-weight: 800;
    color: #0E294B;
    margin-bottom: 0.2rem;
}

.page-sub {
    font-size: 1.05rem;
    color: #476589;
    margin-bottom: 1.5rem;
}

.topic-banner {
    border-radius: 14px;
    padding: 0.9rem 0.95rem;
    height: 144px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    color: #FFFFFF;
    text-align: center;
    margin-bottom: 0.75rem;
}

.topic-art-wrap {
    height: 145px;
    display: flex;
    align-items: center;
    justify-content: center;
    padding: 0.2rem 0.75rem 0.45rem 0.75rem;
}

.topic-art-wrap svg {
    max-height: 132px;
    width: auto;
    max-width: 100%;
}

.topic-banner h3 {
    margin: 0 0 0.35rem 0;
    font-size: 1.25rem;
    font-weight: 800;
    color: #FFFFFF;
}

.topic-banner p {
    margin: 0;
    font-size: 0.88rem;
    opacity: 0.93;
    line-height: 1.4;
}

.result-kicker {
    font-size: 0.88rem;
    font-weight: 700;
    color: #334E68;
    text-transform: uppercase;
    letter-spacing: 0.05em;
}

.result-title {
    font-size: 1.65rem;
    font-weight: 800;
    color: #0D9488;
    line-height: 1.2;
    margin: 0.25rem 0 0.65rem 0;
}

.section-label {
    font-size: 0.92rem;
    font-weight: 800;
    color: #0F294A;
    margin-top: 0.85rem;
    margin-bottom: 0.25rem;
}

.soft-box {
    background: #F4F9FF;
    border-left: 4px solid #1D63B8;
    border-radius: 10px;
    padding: 0.75rem 0.9rem;
    color: #1E3A5F;
    font-size: 0.94rem;
    line-height: 1.55;
    white-space: pre-line;
}

.teal-box {
    background: #F0FDFA;
    border-left: 4px solid #0D9488;
    border-radius: 10px;
    padding: 0.75rem 0.9rem;
    color: #134E4A;
    font-size: 0.94rem;
    line-height: 1.55;
    white-space: pre-line;
}

.warn-box {
    background: #FFF7ED;
    border-left: 4px solid #EA580C;
    border-radius: 10px;
    padding: 0.75rem 0.9rem;
    color: #7C2D12;
    font-size: 0.93rem;
    line-height: 1.5;
    margin-top: 0.45rem;
}

.level-pill {
    display: inline-block;
    padding: 0.22rem 0.75rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 800;
    letter-spacing: 0.05em;
    background: #DBEAFE;
    color: #1D4ED8;
    margin-bottom: 0.5rem;
}

.banner-cta {
    background: linear-gradient(90deg, #1D63B8 0%, #1CA3A3 100%);
    color: #FFFFFF;
    border-radius: 14px;
    padding: 0.9rem 1.4rem;
    font-size: 1.15rem;
    font-weight: 800;
    text-align: center;
    box-shadow: 0 10px 24px rgba(28, 163, 163, 0.22);
    margin: 1rem 0 0.85rem 0;
}

.footer-note {
    text-align: center;
    color: #5C7696;
    font-size: 0.84rem;
    margin-top: 1.6rem;
}
</style>
""",
    unsafe_allow_html=True,
)


# ====================================================================
#  PAGE 1: HOME HERO
# ====================================================================
def render_home():
    st.markdown("<div style='height: 1.6rem'></div>", unsafe_allow_html=True)
    col_left, col_right = st.columns([1.15, 1.0], gap="large")

    with col_left:
        st.markdown("<div style='height: 1.2rem'></div>", unsafe_allow_html=True)
        st.markdown('<div class="hero-kicker">SCIENCE CARE</div>', unsafe_allow_html=True)
        st.markdown('<div class="hero-sub">Master Physics & Chemistry</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="hero-desc">'
            "Explore your learning gaps, get clear step-by-step explanations, and build confidence with adaptive practice."
            "</div>",
            unsafe_allow_html=True,
        )
        c1, c2 = st.columns([1, 1.3])
        with c1:
            if st.button("START DIAGNOSIS", type="primary", use_container_width=True):
                go_to("topics")
                st.rerun()
        with c2:
            if st.button("STUDY GUIDE", type="secondary"):
                go_to("tips")
                st.rerun()

    with col_right:
        st.markdown(hero_svg(), unsafe_allow_html=True)

    st.markdown(
        '<div class="footer-note">Student Assistant Expert System &bull; Physics &amp; Chemistry</div>',
        unsafe_allow_html=True,
    )


# ====================================================================
#  PAGE 2: TOPIC SELECTION CARDS
# ====================================================================
def render_topic_card(key: str, grad: str, btn_label: str, target_page: str, title: str, short: str):
    svg_compact = " ".join(line.strip() for line in topic_card_svg(key).splitlines() if line.strip())
    with st.container(border=True):
        st.markdown(
            f'<div class="topic-banner" style="background: {grad};">'
            f'<h3>{title}</h3>'
            f'<p>{short}</p>'
            f'</div>'
            f'<div class="topic-art-wrap">{svg_compact}</div>',
            unsafe_allow_html=True,
        )
        if st.button(btn_label, key=f"card_{key}", type="primary", use_container_width=True):
            go_to(target_page, None if key == "tips" else key)
            st.rerun()


def render_topics():
    top_l, top_r = st.columns([4, 1])
    with top_l:
        st.markdown('<div class="brand-bar">🧪 SCIENCE CARE</div>', unsafe_allow_html=True)
    with top_r:
        if st.button("← Home", type="secondary", use_container_width=True):
            go_to("home")
            st.rerun()

    st.markdown('<div class="page-title">How Can We Help You?</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="page-sub">Choose the Physics or Chemistry topic you want to practice today.</div>',
        unsafe_allow_html=True,
    )

    cards = [
        ("newton", "linear-gradient(135deg, #1E4E8C 0%, #2B72C9 100%)", "START", "lesson"),
        ("ohm", "linear-gradient(135deg, #0D2C54 0%, #1B4B8A 100%)", "START", "lesson"),
        ("chem_eq", "linear-gradient(135deg, #0F766E 0%, #2DD4BF 100%)", "START", "lesson"),
        ("mole", "linear-gradient(135deg, #0369A1 0%, #38BDF8 100%)", "START", "lesson"),
        ("tips", "linear-gradient(135deg, #0D9488 0%, #14B8A6 100%)", "EXPLORE", "tips"),
    ]

    # Row 1: 3 cards
    row1 = st.columns(3, gap="medium")
    for idx, col in enumerate(row1):
        key, grad, btn_label, target_page = cards[idx]
        meta = LESSON_META[key]
        with col:
            render_topic_card(key, grad, btn_label, target_page, meta["title"], meta["short"])

    st.markdown("<div style='height: 0.6rem'></div>", unsafe_allow_html=True)

    # Row 2: 2 centered cards
    spacer_l, col_a, col_b, spacer_r = st.columns([0.45, 1.2, 1.2, 0.45], gap="medium")
    with col_a:
        key, grad, btn_label, target_page = cards[3]
        meta = LESSON_META[key]
        render_topic_card(key, grad, btn_label, target_page, meta["title"], meta["short"])

    with col_b:
        key, grad, btn_label, target_page = cards[4]
        render_topic_card(
            key,
            grad,
            btn_label,
            target_page,
            "Study Recommendations",
            "Discover smart study habits and key formulas for Physics and Chemistry.",
        )


# ====================================================================
#  PAGE 3: DIAGNOSTIC & ADAPTIVE PRACTICE WORKSPACE
# ====================================================================
def render_lesson():
    lesson = st.session_state.lesson
    meta = LESSON_META[lesson]
    questions = QUESTIONS[lesson]

    # Top bar
    nav_l, nav_c, nav_r = st.columns([1.2, 3.6, 1.2])
    with nav_l:
        if st.button("← Topics", type="secondary", use_container_width=True):
            go_to("topics")
            st.rerun()
    with nav_r:
        if st.button("Study Tips", type="secondary", use_container_width=True):
            go_to("tips")
            st.rerun()

    st.markdown(
        f"<div style='text-align:center;'>"
        f"<div class='page-title'>{meta['subject']}: {meta['title']}</div>"
        f"<div class='page-sub'>Please answer the following diagnostic questions about your understanding.</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    col_art, col_mid, col_res = st.columns([0.95, 1.65, 1.4], gap="medium")

    # Left visual panel
    with col_art:
        with st.container(border=True):
            st.markdown(topic_card_svg(lesson), unsafe_allow_html=True)
            st.markdown(
                f"<div style='text-align:center; padding: 0.3rem 0 0.4rem 0;'>"
                f"<div style='font-size:0.78rem; color:#64748B; font-weight:700;'>KEY FORMULA</div>"
                f"<div style='font-size:1.15rem; color:#0F294A; font-weight:800;'>{meta['formula']}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )

    # Center diagnostic questions + adaptive practice
    with col_mid:
        for idx, q_text in enumerate(questions, start=1):
            q_key = f"q{idx}"
            with st.container(border=True):
                st.markdown(f"**{idx}. {q_text}**")
                choice = st.radio(
                    label=f"Question {idx}",
                    options=["yes", "no"],
                    format_func=lambda v: "YES" if v == "yes" else "NO",
                    horizontal=True,
                    index=0 if st.session_state[q_key] == "yes" else 1,
                    key=f"radio_{lesson}_{q_key}",
                    label_visibility="collapsed",
                )
                st.session_state[q_key] = choice

        if st.button("SUBMIT ANSWERS", type="primary", use_container_width=True):
            submit_diagnostic()
            st.rerun()

        # Adaptive practice section appears after diagnostic submission
        if st.session_state.diag_submitted:
            st.markdown("<div style='height: 0.65rem'></div>", unsafe_allow_html=True)
            gap = st.session_state.gap
            stage = st.session_state.practice_stage

            with st.container(border=True):
                st.markdown("### Adaptive Practice Session")

                # Render previous attempt feedback
                for item in st.session_state.practice_history:
                    if item["correct"]:
                        st.success(f"**[{item['stage']}]** Your answer `{item['user_answer']}` is **Correct! Well done!**")
                    else:
                        st.error(f"**[{item['stage']}]** Your answer `{item['user_answer']}` — **Not quite.** (Expected: `{item['expected']}`)")
                        st.markdown(
                            f"<div class='warn-box'><strong>Why was it wrong?</strong><br>{item['reason']}</div>",
                            unsafe_allow_html=True,
                        )
                        if item["simple"]:
                            st.markdown(
                                f"<div class='soft-box' style='margin-top:0.45rem;'><strong>Let's make it simpler:</strong><br>{item['simple']}</div>",
                                unsafe_allow_html=True,
                            )

                # Active question or final summary
                if stage != "done":
                    if stage == "retry":
                        q_prompt, _accepted, _sol = RETRY[(lesson, gap)]
                        badge_text = "NEW RETRY QUESTION"
                    else:
                        q_prompt, _accepted = get_exercise(lesson, gap, stage)
                        badge_text = f"LEVEL: {stage.upper()}"

                    st.markdown(f"<span class='level-pill'>{badge_text}</span>", unsafe_allow_html=True)
                    st.markdown(f"<div class='soft-box'>{q_prompt}</div>", unsafe_allow_html=True)

                    with st.form(key=f"practice_form_{lesson}_{gap}_{stage}_{len(st.session_state.practice_history)}", clear_on_submit=True):
                        ans = st.text_input("Your answer", placeholder="Type your answer here...")
                        submitted = st.form_submit_button("CHECK ANSWER", type="primary", use_container_width=True)
                        if submitted and ans.strip():
                            st.session_state.answer_input = ans
                            submit_practice_answer()
                            st.rerun()
                else:
                    outcome = st.session_state.practice_outcome
                    badge, msg = get_outcome_feedback(outcome)
                    score = st.session_state.practice_score
                    total = st.session_state.practice_total
                    st.markdown(
                        f"<div class='banner-cta'>Practice Score: {score} / {total} &bull; {badge}</div>",
                        unsafe_allow_html=True,
                    )
                    st.info(msg)
                    c_a, c_b = st.columns(2)
                    with c_a:
                        if st.button("Retry Lesson", type="secondary", use_container_width=True):
                            reset_lesson_state()
                            st.rerun()
                    with c_b:
                        if st.button("All Topics", type="primary", use_container_width=True):
                            go_to("topics")
                            st.rerun()

    # Right diagnosis & explanation panel
    with col_res:
        with st.container(border=True):
            if not st.session_state.diag_submitted:
                st.markdown('<div class="result-kicker">Diagnostic Result</div>', unsafe_allow_html=True)
                st.markdown('<div class="result-title">Awaiting Answers</div>', unsafe_allow_html=True)
                st.write(
                    "Answer the three Yes/No questions in the center panel and click **SUBMIT ANSWERS** to diagnose your learning gap and unlock tailored explanations."
                )
            else:
                gap = st.session_state.gap
                item = KB[(lesson, gap)]
                st.markdown('<div class="result-kicker">Identified Assessment</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="result-title">{item["title"]}</div>', unsafe_allow_html=True)

                st.markdown('<div class="section-label">1) Explanation</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="soft-box">{item["explanation"]}</div>', unsafe_allow_html=True)

                st.markdown('<div class="section-label">2) Solved Example</div>', unsafe_allow_html=True)
                st.markdown(f'<div class="teal-box">{item["example"]}</div>', unsafe_allow_html=True)

                st.markdown('<div class="section-label">Diagnostic Profile</div>', unsafe_allow_html=True)
                for idx, q_text in enumerate(questions, start=1):
                    val = st.session_state[f"q{idx}"].upper()
                    st.markdown(f"- **Q{idx}:** `{val}` — {q_text}")

                st.markdown('<div class="section-label">Recommended Next Step</div>', unsafe_allow_html=True)
                if st.session_state.practice_stage != "done":
                    st.write("Complete the adaptive practice exercise in the center panel to test your understanding.")
                else:
                    _, msg = get_outcome_feedback(st.session_state.practice_outcome)
                    st.write(msg)

    st.markdown(
        '<div class="footer-note">This is an educational rule-based assessment powered by Experta. Practice step by step to strengthen your skills.</div>',
        unsafe_allow_html=True,
    )


# ====================================================================
#  PAGE 4: STUDY TIPS & RECOMMENDATIONS
# ====================================================================
def render_tips():
    st.markdown(
        "<div style='text-align:center;'>"
        "<div class='page-title'>Science Study Recommendations</div>"
        "<div class='page-sub'>Simple daily habits for stronger Physics and Chemistry problem-solving.</div>"
        "</div>",
        unsafe_allow_html=True,
    )

    for row_start in range(0, len(STUDY_TIPS), 2):
        cols = st.columns(2, gap="medium")
        for offset, col in enumerate(cols):
            tip = STUDY_TIPS[row_start + offset]
            with col:
                with st.container(border=True):
                    t_left, t_right = st.columns([3.2, 1.0])
                    with t_left:
                        st.markdown(f"**{tip['title']}**")
                        st.caption(tip["desc"])
                    with t_right:
                        st.markdown(tip_icon_svg(tip["icon"]), unsafe_allow_html=True)

    st.markdown(
        '<div class="banner-cta">Your Understanding Deserves Daily Practice!</div>',
        unsafe_allow_html=True,
    )

    sp1, btn_home, btn_topics, sp2 = st.columns([1.4, 1.1, 1.1, 1.4])
    with btn_home:
        if st.button("BACK TO HOME", type="secondary", use_container_width=True):
            go_to("home")
            st.rerun()
    with btn_topics:
        if st.button("CHOOSE A TOPIC", type="primary", use_container_width=True):
            go_to("topics")
            st.rerun()


# ====================================================================
#  ROUTER
# ====================================================================
page = st.session_state.page
if page == "home":
    render_home()
elif page == "topics":
    render_topics()
elif page == "lesson":
    render_lesson()
elif page == "tips":
    render_tips()
else:
    render_home()
