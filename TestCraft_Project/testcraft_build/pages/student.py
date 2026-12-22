import streamlit as st
from auth import authenticate_user
from database import get_questions


def student_page():
    st.markdown("<div class='eyebrow'>LEARN • PRACTISE • IMPROVE</div>", unsafe_allow_html=True)
    st.title("Student Portal")
    if not st.session_state.get("student_logged_in", False):
        st.markdown("<div class='panel'><h3>Welcome back 👋</h3><p class='small-muted'>Sign in to view questions shared by your faculty.</p></div>", unsafe_allow_html=True)
        with st.form("student_login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in to TestCraft", use_container_width=True)
        if submitted:
            if authenticate_user(username, password, "student"):
                st.session_state.student_logged_in = True
                st.session_state.student_name = username
                st.rerun()
            else:
                st.error("Invalid student username or password.")
        return

    top1, top2 = st.columns([5, 1])
    top1.markdown(f"### Hello, {st.session_state.get('student_name', 'Student')}! 👋")
    if top2.button("Log out", key="student_logout"):
        st.session_state.student_logged_in = False
        st.rerun()

    questions = get_questions()
    mcq_count = sum(q["question_type"] == "MCQ" for q in questions)
    c1, c2, c3 = st.columns(3)
    c1.metric("Available questions", len(questions))
    c2.metric("MCQ questions", mcq_count)
    c3.metric("Other questions", len(questions) - mcq_count)
    st.markdown("## Your question library")
    if not questions:
        st.info("No questions have been published yet. Please check again later.")
        return

    filter_type = st.selectbox("Filter by question type", ["All", "MCQ", "Fill in the blanks", "Short Answer"])
    visible = [q for q in questions if filter_type == "All" or q["question_type"] == filter_type]
    if not visible:
        st.info("There are no questions in this category yet.")
    for index, q in enumerate(visible, 1):
        with st.container():
            st.markdown(f"<div class='question-card'><div class='question-label'>QUESTION {index} · {q['question_type'].upper()}</div><div class='question-text'>{q['question']}</div></div>", unsafe_allow_html=True)
            if q["question_type"] == "MCQ":
                options = q["options_list"]
                if options:
                    selected = st.radio("Choose your answer", options, key=f"student_mcq_{q['id']}", index=None)
                    with st.expander("Check answer"):
                        if selected is None:
                            st.info("Select an option first.")
                        elif selected.strip().casefold() == q["answer"].strip().casefold():
                            st.success("Correct! Great work.")
                        else:
                            st.warning("Not quite. Review the correct answer below.")
                            st.write(f"Correct answer: **{q['answer']}**")
                else:
                    st.warning("Options are missing for this saved MCQ. Ask faculty to regenerate and save this question.")
                    with st.expander("Show answer"):
                        st.write(q["answer"])
            else:
                with st.expander("Show answer"):
                    st.success(q["answer"])
            st.divider()
