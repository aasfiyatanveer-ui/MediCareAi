import streamlit as st
import random, time
from utils.db import create_user, get_user_by_email, update_otp, verify_email, verify_phone
from utils.auth import hash_password, generate_otp, validate_email, validate_phone, validate_password, is_otp_valid

def render():
    def nav(p):
        st.session_state.page = p
        st.rerun()

    step = st.session_state.get("reg_step", 1)
    data = st.session_state.get("reg_data", {})

    # Step progress bar
    steps_html = ""
    labels = ["Personal Info", "Verify Email", "Verify Phone", "Done! 🎉"]
    for i in range(1, 5):
        if i < step:
            cls = "step-done"
        elif i == step:
            cls = "step-active"
        else:
            cls = "step-inactive"
        steps_html += f'<div class="step-dot {cls}">{i}</div>'
        if i < 4:
            line_cls = "step-line-done" if i < step else "step-line-inactive"
            steps_html += f'<div class="step-line {line_cls}"></div>'

    st.markdown(f"""
    <div style="text-align:center;margin-bottom:6px;">
        <div style="font-size:1.6rem;font-weight:900;color:#0277bd;">📝 Create Your Account</div>
        <div style="color:#90a4ae;font-size:.9rem;">Step {step} of 4 — {labels[step-1]}</div>
    </div>
    <div class="step-bar">{steps_html}</div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:

        # ── STEP 1: Registration form ────────────────────────────────────────
        if step == 1:
            st.markdown('<div class="auth-logo" style="text-align:center">🧒</div>', unsafe_allow_html=True)
            with st.form("reg_form"):
                st.markdown("#### 👤 Full Name")
                full_name = st.text_input("", placeholder="Your full name", label_visibility="collapsed")

                st.markdown("#### 📧 Email Address")
                email = st.text_input("", placeholder="you@example.com", label_visibility="collapsed")

                st.markdown("#### 📱 Phone Number")
                phone = st.text_input("", placeholder="+91 9876543210", label_visibility="collapsed")

                c1, c2 = st.columns(2)
                with c1:
                    st.markdown("#### 🎂 Date of Birth")
                    dob = st.date_input("", label_visibility="collapsed")
                with c2:
                    st.markdown("#### 🚻 Gender")
                    gender = st.selectbox("", ["Male", "Female", "Other"], label_visibility="collapsed")

                st.markdown("#### 🩸 Blood Group")
                blood_group = st.selectbox("", ["A+","A-","B+","B-","AB+","AB-","O+","O-","Don't Know"], label_visibility="collapsed")

                st.markdown("#### 🔒 Password")
                password = st.text_input("", type="password", placeholder="Min. 8 chars, 1 uppercase, 1 number", label_visibility="collapsed")

                st.markdown("#### 🔒 Confirm Password")
                confirm = st.text_input("", type="password", placeholder="Re-enter password", label_visibility="collapsed")

                submitted = st.form_submit_button("➡️ Continue to Verification", use_container_width=True)

            if submitted:
                errors = []
                if not all([full_name, email, phone, password, confirm]):
                    errors.append("Please fill in all fields.")
                if email and not validate_email(email):
                    errors.append("Invalid email format.")
                if phone and not validate_phone(phone):
                    errors.append("Invalid phone number (include country code, e.g. +91).")
                pw_errors = validate_password(password)
                if pw_errors:
                    errors.append("Password must have: " + ", ".join(pw_errors))
                if password != confirm:
                    errors.append("Passwords do not match.")
                if get_user_by_email(email.strip().lower()):
                    errors.append("Email already registered. Please login.")

                if errors:
                    for e in errors:
                        st.markdown(f'<div class="alert-warning">⚠️ {e}</div>', unsafe_allow_html=True)
                else:
                    otp_email = generate_otp()
                    otp_phone = generate_otp()
                    user_id = create_user(
                        full_name.strip(), email.strip().lower(),
                        phone.strip(), hash_password(password),
                        str(dob), gender, blood_group
                    )
                    if user_id is None:
                        st.markdown('<div class="alert-danger">❌ Phone number already registered.</div>', unsafe_allow_html=True)
                    else:
                        update_otp(user_id, email_otp=otp_email, phone_otp=otp_phone)
                        st.session_state.reg_data = {
                            "user_id": user_id, "email": email.strip().lower(),
                            "phone": phone.strip(), "full_name": full_name.strip(),
                            "email_otp": otp_email, "phone_otp": otp_phone,
                        }
                        st.session_state.reg_step = 2
                        st.rerun()

        # ── STEP 2: Email OTP ────────────────────────────────────────────────
        elif step == 2:
            email_otp = data.get("email_otp", "")
            st.markdown(f"""
            <div class="otp-box">
                <div style="font-size:2.5rem">📧</div>
                <div style="font-weight:800;color:#0277bd;font-size:1.1rem;">Check Your Email!</div>
                <div style="color:#78909c;margin-top:6px;">
                    We sent a 6-digit code to<br>
                    <strong style="color:#4fc3f7">{data.get('email','')}</strong>
                </div>
                <div style="background:#e3f2fd;border-radius:10px;padding:8px;margin-top:12px;
                            font-size:0.85rem;color:#0277bd;">
                    💡 Demo Mode: Your OTP is <strong style="font-size:1.1rem;color:#e53935">{email_otp}</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.form("email_otp_form"):
                st.markdown("#### 🔢 Enter 6-Digit Email OTP")
                entered = st.text_input("", placeholder="e.g. 123456", max_chars=6, label_visibility="collapsed")
                submitted = st.form_submit_button("✅ Verify Email", use_container_width=True)

            if submitted:
                if entered.strip() == email_otp:
                    verify_email(data["user_id"])
                    st.session_state.reg_step = 3
                    st.rerun()
                else:
                    st.markdown('<div class="alert-danger">❌ Wrong OTP! Try again.</div>', unsafe_allow_html=True)

            if st.button("⬅️ Back"):
                st.session_state.reg_step = 1

        # ── STEP 3: Phone OTP ────────────────────────────────────────────────
        elif step == 3:
            phone_otp = data.get("phone_otp", "")
            st.markdown(f"""
            <div class="otp-box">
                <div style="font-size:2.5rem">📱</div>
                <div style="font-weight:800;color:#0277bd;font-size:1.1rem;">Verify Your Phone!</div>
                <div style="color:#78909c;margin-top:6px;">
                    We sent an SMS code to<br>
                    <strong style="color:#4fc3f7">{data.get('phone','')}</strong>
                </div>
                <div style="background:#f3e5f5;border-radius:10px;padding:8px;margin-top:12px;
                            font-size:0.85rem;color:#6a1b9a;">
                    💡 Demo Mode: Your OTP is <strong style="font-size:1.1rem;color:#e53935">{phone_otp}</strong>
                </div>
            </div>
            """, unsafe_allow_html=True)

            with st.form("phone_otp_form"):
                st.markdown("#### 🔢 Enter 6-Digit Phone OTP")
                entered = st.text_input("", placeholder="e.g. 654321", max_chars=6, label_visibility="collapsed")
                submitted = st.form_submit_button("✅ Verify Phone Number", use_container_width=True)

            if submitted:
                if entered.strip() == phone_otp:
                    verify_phone(data["user_id"])
                    st.session_state.reg_step = 4
                    st.rerun()
                else:
                    st.markdown('<div class="alert-danger">❌ Wrong OTP! Try again.</div>', unsafe_allow_html=True)

            if st.button("⬅️ Back"):
                st.session_state.reg_step = 2

        # ── STEP 4: Done ─────────────────────────────────────────────────────
        elif step == 4:
            st.balloons()
            st.markdown(f"""
            <div style="text-align:center;padding:30px 20px;background:white;border-radius:24px;
                        box-shadow:0 8px 32px rgba(79,195,247,0.2);">
                <div style="font-size:5rem">🎉</div>
                <div style="font-size:1.8rem;font-weight:900;color:#0277bd;">You're All Set!</div>
                <div style="color:#78909c;margin:10px 0 20px;">
                    Welcome to MediCare AI, <strong style="color:#4fc3f7">{data.get('full_name','')}</strong>! 💙<br>
                    Your account is verified and ready to use!
                </div>
                <div style="background:#e8f5e9;border-radius:14px;padding:14px;margin:10px 0;">
                    ✅ Email Verified &nbsp;|&nbsp; ✅ Phone Verified
                </div>
            </div>
            """, unsafe_allow_html=True)
            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("🔑 Login Now", use_container_width=True):
                st.session_state.reg_step = 1
                st.session_state.reg_data = {}
                nav("login")
