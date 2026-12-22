import streamlit as st
from auth import authenticate_user
from database import save_question
from pdf_reader import extract_text
from question_generator import generate_questions


def faculty_page():
    st.markdown("<div class='eyebrow'>CREATE • CURATE • SHARE</div>", unsafe_allow_html=True)
    st.title("Faculty Workspace")
    if not st.session_state.get("faculty_logged_in", False):
        st.markdown("<div class='panel'><h3>Faculty sign in</h3><p class='small-muted'>Upload learning material and create practice questions for students.</p></div>", unsafe_allow_html=True)
        with st.form("faculty_login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in as faculty", use_container_width=True)
        if submitted:
            if authenticate_user(username, password, "faculty"):
                st.session_state.faculty_logged_in = True
                st.session_state.faculty_name = username
                st.rerun()
            else:
                st.error("Invalid faculty username or password.")
        return

    a, b = st.columns([5, 1])
    a.markdown(f"### Welcome, {st.session_state.get('faculty_name', 'Faculty')}! 👩‍🏫")
    if b.button("Log out", key="faculty_logout"):
        st.session_state.faculty_logged_in = False
        st.session_state.pop("generated_questions", None)
        st.rerun()

    st.markdown("<div class='panel'><h3>📄 Upload study material</h3><p class='small-muted'>Upload a text-based PDF. TestCraft will extract its text and draft practice questions.</p></div>", unsafe_allow_html=True)
    uploaded = st.file_uploader("Choose PDF notes", type=["pdf"], key="faculty_pdf")
    question_type = st.selectbox("Question format", ["MCQ", "Fill in the blanks", "Short Answer"])
    if st.button("✨ Generate questions", use_container_width=True):
        if not uploaded:
            st.warning("Please upload a PDF first.")
        else:
            try:
                text = extract_text(uploaded)
                if not text:
                    st.error("No selectable text was found. If this is a scanned PDF, run OCR before uploading.")
                else:
                    generated = generate_questions(text, question_type)
                    if generated:
                        st.session_state.generated_questions = generated
                        st.session_state.generated_type = question_type
                        st.success(f"Generated {len(generated)} questions.")
                    else:
                        st.warning("Not enough suitable text was found to generate this question type. Try a longer PDF.")
            except Exception as exc:
                st.error(f"Could not read this PDF: {exc}")

    for i, q in enumerate(st.session_state.get("generated_questions", [])):
        with st.container():
            st.markdown(f"<div class='question-card'><div class='question-label'>DRAFT QUESTION {i+1}</div><div class='question-text'>{q['question']}</div></div>", unsafe_allow_html=True)
            options = q.get("options", [])
            if options:
                st.caption("Answer choices")
                for opt in options:
                    st.write(f"• {opt}")
            with st.expander("Preview correct answer"):
                st.success(q["answer"])
            if st.button("Publish to student portal", key=f"publish_{i}"):
                save_question(q["question"], q["answer"], st.session_state.generated_type, options)
                st.success("Published! Students can now see this question and its options.")
