import streamlit as st
from utils.db import get_user_by_email
from utils.auth import verify_password

def render():
    def nav(p):
        st.session_state.page = p
        st.rerun()

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("""
        <div class="auth-container">
            <div class="auth-logo">🏥</div>
            <div class="auth-title">Welcome Back!</div>
            <div class="auth-sub">Login to your MediCare AI account 💙</div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            st.markdown("#### 📧 Email Address")
            email = st.text_input("", placeholder="you@example.com", label_visibility="collapsed")

            st.markdown("#### 🔒 Password")
            password = st.text_input("", type="password", placeholder="Your password", label_visibility="collapsed")

            st.markdown("<br>", unsafe_allow_html=True)
            submitted = st.form_submit_button("🔑 Login to MediCare AI", use_container_width=True)

        if submitted:
            if not email or not password:
                st.markdown('<div class="alert-warning">⚠️ Please fill in all fields!</div>', unsafe_allow_html=True)
            else:
                user = get_user_by_email(email.strip().lower())
                if user and verify_password(password, user["password_hash"]):
                    st.session_state.user = user
                    st.balloons()
                    st.markdown(f'<div class="alert-success">✅ Welcome back, {user["full_name"].split()[0]}! 🎉</div>', unsafe_allow_html=True)
                    import time; time.sleep(1)
                    nav("predict")
                else:
                    st.markdown('<div class="alert-danger">❌ Invalid email or password. Please try again!</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📝 Create Account", use_container_width=True):
                nav("register")
        with c2:
            if st.button("🏠 Back to Home", use_container_width=True):
                nav("home")

        st.markdown("""
        <div style="text-align:center;margin-top:20px;padding:14px;
                    background:#f0f8ff;border-radius:14px;font-size:0.85rem;color:#78909c;">
            🔒 Your data is safe & encrypted with us! 💙
        </div>
        """, unsafe_allow_html=True)
