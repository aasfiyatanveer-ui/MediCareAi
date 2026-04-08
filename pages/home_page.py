import streamlit as st

def render():
    def nav(p):
        st.session_state.page = p
        st.rerun()

    # ── Hero ──────────────────────────────────────────────────────────────────
    st.markdown("""
    <div class="hero-banner">
        <div class="hero-title">🏥 MediCare AI</div>
        <div class="hero-sub">Your Friendly Smart Health Companion 🌟</div>
        <div style="font-size:1rem;color:rgba(255,255,255,0.85);margin-top:8px;">
            Tell us your symptoms — we'll help you understand what's happening! 💪
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── CTA buttons ───────────────────────────────────────────────────────────
    c1, c2, c3 = st.columns([1, 1, 1])
    with c1:
        if st.button("🔬 Check Symptoms Now", use_container_width=True):
            if st.session_state.user:
                nav("predict")
            else:
                nav("login")
    with c2:
        if st.button("📝 Create Free Account", use_container_width=True):
            nav("register")
    with c3:
        if st.button("🔑 Login to Account", use_container_width=True):
            nav("login")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Feature cards ─────────────────────────────────────────────────────────
    st.markdown("<div class='section-header'>✨ What Can MediCare AI Do?</div>", unsafe_allow_html=True)
    feats = [
        ("🤒","Check Symptoms","Enter your symptoms and get instant disease predictions with AI!"),
        ("💊","Medications","Get info about medicines that can help you feel better."),
        ("🛡️","Prevention Tips","Learn how to stay healthy and prevent diseases."),
        ("👨‍⚕️","Find a Doctor","Know exactly which type of doctor to visit!"),
        ("📊","Health History","Keep track of all your health checks over time."),
        ("🌡️","Vital Signs","Track temperature, weight & more for better insights."),
    ]
    cols = st.columns(3)
    for i, (icon, title, desc) in enumerate(feats):
        with cols[i % 3]:
            st.markdown(f"""
            <div class="feat-card">
                <div class="feat-icon">{icon}</div>
                <div class="feat-title">{title}</div>
                <div class="feat-desc">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── How it works ─────────────────────────────────────────────────────────
    st.markdown("<div class='section-header'>🚀 How It Works</div>", unsafe_allow_html=True)
    steps = [
        ("1️⃣", "Create Account", "Register with your email & phone number in seconds."),
        ("2️⃣", "Enter Symptoms", "Select the symptoms you're feeling from our easy list."),
        ("3️⃣", "Add Vitals", "Add your temperature, weight, age for better accuracy."),
        ("4️⃣", "Get Results", "Our AI predicts the disease with causes, prevention & medicines!"),
    ]
    sc = st.columns(4)
    for i, (num, title, desc) in enumerate(steps):
        with sc[i]:
            st.markdown(f"""
            <div class="card" style="text-align:center;padding:20px 14px;">
                <div style="font-size:2.2rem;margin-bottom:8px;">{num}</div>
                <div style="font-weight:800;color:#0277bd;font-size:1rem;">{title}</div>
                <div style="font-size:0.82rem;color:#78909c;margin-top:6px;">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Health tips ──────────────────────────────────────────────────────────
    st.markdown("<div class='section-header'>💡 Daily Health Tips for Everyone!</div>", unsafe_allow_html=True)
    tips = [
        "🥤 Drink 8 glasses of water every day!",
        "🏃 Exercise for at least 30 minutes daily.",
        "😴 Sleep 7–9 hours for a healthy body.",
        "🥦 Eat fruits and vegetables every meal.",
        "😊 Manage stress — laugh, relax and breathe!",
        "🙌 Wash hands regularly to prevent infections.",
    ]
    tc = st.columns(2)
    for i, tip in enumerate(tips):
        with tc[i % 2]:
            st.markdown(f"""
            <div style="background:white;border-radius:14px;padding:12px 18px;
                        margin:6px 0;border-left:4px solid #4fc3f7;
                        box-shadow:0 2px 8px rgba(0,0,0,0.05);
                        font-weight:600;color:#37474f;font-size:0.95rem;">
                {tip}
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div style="text-align:center;color:#90a4ae;font-size:0.85rem;padding:16px;
                background:white;border-radius:16px;margin-top:10px;">
        ⚕️ <strong>MediCare AI</strong> is for informational purposes only.
        Always consult a qualified healthcare professional for medical advice. 💙
    </div>
    """, unsafe_allow_html=True)
