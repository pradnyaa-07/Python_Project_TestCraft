import streamlit as st
from auth import authenticate_user, create_user
from database import get_questions, get_users, delete_question


def admin_page():
    st.markdown("<div class='eyebrow'>CONTROL CENTER</div>", unsafe_allow_html=True)
    st.title("Administrator Dashboard")
    if not st.session_state.get("admin_logged_in", False):
        st.markdown("<div class='panel'><h3>Admin sign in 🔐</h3><p class='small-muted'>Manage faculty, student accounts and published questions.</p></div>", unsafe_allow_html=True)
        with st.form("admin_login"):
            username = st.text_input("Username")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Sign in as admin", use_container_width=True)
        if submitted:
            if authenticate_user(username, password, "admin"):
                st.session_state.admin_logged_in = True
                st.rerun()
            else:
                st.error("Invalid admin username or password.")
        return

    if st.button("Log out", key="admin_logout"):
        st.session_state.admin_logged_in = False
        st.rerun()
    users, questions = get_users(), get_questions()
    x, y, z = st.columns(3)
    x.metric("Registered users", len(users))
    y.metric("Published questions", len(questions))
    z.metric("Faculty accounts", sum(u["role"] == "faculty" for u in users))

    st.markdown("## Create an account")
    with st.form("create_user_form"):
        new_username = st.text_input("New username")
        new_password = st.text_input("Temporary password", type="password")
        role = st.selectbox("Account type", ["faculty", "student"])
        submitted = st.form_submit_button("Create account")
    if submitted:
        ok, message = create_user(new_username, new_password, role)
        (st.success if ok else st.error)(message)

    st.markdown("## User accounts")
    if users:
        st.dataframe([{"ID": u["id"], "Username": u["username"], "Role": u["role"].title()} for u in users], use_container_width=True, hide_index=True)
    else:
        st.info("No accounts created yet.")

    st.markdown("## Published questions")
    for q in questions:
        with st.expander(f"{q['question_type']} · {q['question'][:90]}"):
            st.write(q["question"])
            if q["options_list"]:
                st.write("Options:", " · ".join(q["options_list"]))
            st.caption(f"Answer: {q['answer']}")
            if st.button("Delete question", key=f"delete_{q['id']}"):
                delete_question(q["id"])
                st.rerun()
