import streamlit as st
from database import init_db
from styles import load_css, brand_header

st.set_page_config(page_title="TestCraft | AI Question Generator", page_icon="✦", layout="wide", initial_sidebar_state="collapsed")
init_db()
load_css()
brand_header()

if "active_role" not in st.session_state:
    st.session_state.active_role = "Home"

with st.sidebar:
    st.markdown("## ✦ TestCraft")
    st.caption("Your assessment workspace")
    page = st.radio("Navigate", ["Home", "Admin", "Faculty", "Student"], index=["Home", "Admin", "Faculty", "Student"].index(st.session_state.active_role))
    st.session_state.active_role = page

if page == "Home":
    st.markdown("""<div class='hero'><div class='eyebrow'>SMARTER ASSESSMENTS START HERE</div><h1>Turn your study notes<br>into <span style='color:#6756e8'>better questions.</span></h1><p>TestCraft helps faculty create practice questions from PDF notes and gives students one simple place to learn, practise and check their answers.</p></div>""", unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    for col, icon, title, copy in [(c1,"🛡️","Admin control","Create accounts and manage the question library."),(c2,"👩‍🏫","Faculty studio","Upload PDF notes and generate questions in seconds."),(c3,"🎓","Student portal","Practise MCQs and review answers in one place.")]:
        with col:
            st.markdown(f"<div class='feature'><div class='feature-icon'>{icon}</div><div class='feature-title'>{title}</div><div class='feature-copy'>{copy}</div></div>", unsafe_allow_html=True)
    st.write("")
    st.markdown("### Get started")
    l1,l2,l3 = st.columns(3)
    if l1.button("Admin login →", use_container_width=True): st.session_state.active_role="Admin"; st.rerun()
    if l2.button("Faculty login →", use_container_width=True): st.session_state.active_role="Faculty"; st.rerun()
    if l3.button("Student login →", use_container_width=True): st.session_state.active_role="Student"; st.rerun()
    st.caption("TestCraft · AI-powered question generation platform")
elif page == "Admin":
    from pages.admin import admin_page
    admin_page()
elif page == "Faculty":
    from pages.faculty import faculty_page
    faculty_page()
elif page == "Student":
    from pages.student import student_page
    student_page()
