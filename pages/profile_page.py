
import json
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from disease_info import DISEASE_INFO
# ... rest of imports
def render():
    def nav(p):
        st.session_state.page = p
        st.rerun()

    if "user" not in st.session_state or st.session_state.user is None:
        st.markdown('<div class="alert-warning">⚠️ Please login to view your profile!</div>', unsafe_allow_html=True)
        if st.button("🔑 Login"):
            nav("login")
        return

    user = st.session_state.user
    history = get_user_history(user["id"], limit=100)

    # Profile header
    gender_emoji = {"Male": "👦", "Female": "👧", "Other": "🧑"}.get(user.get("gender", ""), "🧑")
    blood_color = {"A+": "#ef5350","A-": "#ef9a9a","B+": "#42a5f5","B-": "#90caf9",
                   "AB+": "#ab47bc","AB-": "#ce93d8","O+": "#66bb6a","O-": "#a5d6a7"}.get(user.get("blood_group",""), "#90a4ae")

    st.markdown(f"""
    <div style="background:linear-gradient(135deg,#4fc3f7,#ce93d8);border-radius:24px;
                padding:32px;text-align:center;margin-bottom:24px;
                box-shadow:0 8px 32px rgba(79,195,247,0.3);">
        <div class="profile-avatar">{gender_emoji}</div>
        <div style="font-size:1.9rem;font-weight:900;color:white;">{user['full_name']}</div>
        <div style="color:rgba(255,255,255,0.85);margin-top:6px;font-size:1rem;">
            📧 {user['email']} &nbsp;|&nbsp; 📱 {user['phone']}
        </div>
        <div style="margin-top:12px;display:flex;justify-content:center;gap:12px;flex-wrap:wrap;">
            <span style="background:rgba(255,255,255,0.25);border-radius:20px;padding:5px 16px;
                          color:white;font-weight:700;font-size:.9rem;">
                {'✅ Email Verified' if user.get('email_verified') else '⏳ Email Pending'}
            </span>
            <span style="background:rgba(255,255,255,0.25);border-radius:20px;padding:5px 16px;
                          color:white;font-weight:700;font-size:.9rem;">
                {'✅ Phone Verified' if user.get('phone_verified') else '⏳ Phone Pending'}
            </span>
            <span style="background:{blood_color};border-radius:20px;padding:5px 16px;
                          color:white;font-weight:800;font-size:.9rem;">
                🩸 {user.get('blood_group', 'N/A')}
            </span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["👤 My Profile", "📊 Health Stats", "⚙️ Edit Profile"])

    with tab1:
        col1, col2 = st.columns(2)
        fields = [
            ("👤 Full Name", user.get("full_name", "—")),
            ("📧 Email", user.get("email", "—")),
            ("📱 Phone", user.get("phone", "—")),
            ("🎂 Date of Birth", user.get("dob", "—")),
            ("🚻 Gender", user.get("gender", "—")),
            ("🩸 Blood Group", user.get("blood_group", "—")),
        ]
        for i, (label, val) in enumerate(fields):
            with (col1 if i % 2 == 0 else col2):
                st.markdown(f"""
                <div style="background:white;border-radius:14px;padding:14px 18px;
                            margin:6px 0;box-shadow:0 2px 10px rgba(0,0,0,0.05);
                            border-left:4px solid #4fc3f7;">
                    <div style="font-size:.78rem;color:#90a4ae;font-weight:700;">{label}</div>
                    <div style="font-size:1.05rem;font-weight:700;color:#37474f;margin-top:2px;">{val}</div>
                </div>
                """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            if st.button("🔬 Check Symptoms", use_container_width=True):
                nav("predict")
        with col_b:
            if st.button("📋 View History", use_container_width=True):
                nav("history")
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🚪 Logout", use_container_width=True):
            st.session_state.user = None
            st.session_state.pop("last_result", None)
            nav("home")

    with tab2:
        if not history:
            st.markdown("""
            <div style="text-align:center;padding:40px;background:white;border-radius:20px;">
                <div style="font-size:3rem">📊</div>
                <div style="font-weight:700;color:#90a4ae;">No health data yet!</div>
                <div style="color:#b0bec5;font-size:.9rem;">Complete your first symptom check to see stats.</div>
            </div>
            """, unsafe_allow_html=True)
        else:
            diseases = [h["predicted_disease"] for h in history]
            disease_counts = {}
            for d in diseases:
                disease_counts[d] = disease_counts.get(d, 0) + 1
            top_disease = max(disease_counts, key=disease_counts.get)
            temps = [h["temperature"] for h in history if h.get("temperature")]
            weights = [h["weight"] for h in history if h.get("weight")]
            avg_temp = round(sum(temps) / len(temps), 1) if temps else "N/A"
            avg_weight = round(sum(weights) / len(weights), 1) if weights else "N/A"

            sc1, sc2, sc3, sc4 = st.columns(4)
            metrics = [
                (str(len(history)), "Total Checks", "🔬"),
                (str(len(set(diseases))), "Conditions Found", "🏥"),
                (f"{avg_temp}°F" if avg_temp != "N/A" else "—", "Avg Temperature", "🌡️"),
                (f"{avg_weight} kg" if avg_weight != "N/A" else "—", "Avg Weight", "⚖️"),
            ]
            for col, (val, lbl, icon) in zip([sc1, sc2, sc3, sc4], metrics):
                with col:
                    st.markdown(f'<div class="metric-card"><div class="metric-val">{val}</div><div class="metric-label">{icon} {lbl}</div></div>', unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown('<div class="section-header">🏥 Conditions Detected</div>', unsafe_allow_html=True)
            sorted_diseases = sorted(disease_counts.items(), key=lambda x: x[1], reverse=True)
            for d, cnt in sorted_diseases[:8]:
                info = DISEASE_INFO.get(d, {})
                emoji = info.get("emoji", "🏥")
                pct = round(cnt / len(diseases) * 100)
                st.markdown(f"""
                <div style="display:flex;align-items:center;gap:10px;margin:8px 0;
                            background:white;border-radius:12px;padding:12px 16px;
                            box-shadow:0 2px 8px rgba(0,0,0,0.05);">
                    <span style="font-size:1.5rem;">{emoji}</span>
                    <div style="flex:1;">
                        <div style="font-weight:700;color:#37474f;">{d}</div>
                        <div style="background:#e3f2fd;border-radius:6px;height:8px;margin-top:4px;">
                            <div style="width:{pct}%;height:100%;border-radius:6px;background:#4fc3f7;"></div>
                        </div>
                    </div>
                    <span style="font-weight:800;color:#4fc3f7;">{cnt}x</span>
                </div>
                """, unsafe_allow_html=True)

            # Temperature chart
            if len(temps) > 1:
                st.markdown('<div class="section-header">🌡️ Temperature Trend</div>', unsafe_allow_html=True)
                import plotly.graph_objects as go
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    y=temps[::-1], mode='lines+markers',
                    line=dict(color='#4fc3f7', width=3),
                    marker=dict(size=8, color='#29b6f6'),
                    fill='tozeroy', fillcolor='rgba(79,195,247,0.12)',
                    name='Temperature'
                ))
                fig.add_hline(y=98.6, line_dash="dash", line_color="#43a047", annotation_text="Normal 98.6°F")
                fig.add_hline(y=99.5, line_dash="dash", line_color="#e53935", annotation_text="Fever threshold")
                fig.update_layout(
                    paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)',
                    font_family='Nunito', height=250,
                    margin=dict(l=10, r=10, t=10, b=10),
                    yaxis=dict(title="°F", range=[95, 106]),
                    xaxis=dict(title="Check #"),
                    showlegend=False
                )
                st.plotly_chart(fig, use_container_width=True)

    with tab3:
        st.markdown('<div class="section-header">✏️ Update Your Profile</div>', unsafe_allow_html=True)
        with st.form("edit_profile"):
            full_name = st.text_input("👤 Full Name", value=user.get("full_name", ""))
            c1, c2 = st.columns(2)
            with c1:
                import datetime
                try:
                    dob_val = datetime.date.fromisoformat(user.get("dob", "2000-01-01"))
                except:
                    dob_val = datetime.date(2000, 1, 1)
                dob = st.date_input("🎂 Date of Birth", value=dob_val)
            with c2:
                gender = st.selectbox("🚻 Gender", ["Male","Female","Other"],
                                      index=["Male","Female","Other"].index(user.get("gender","Male")) if user.get("gender") in ["Male","Female","Other"] else 0)
            blood_group = st.selectbox("🩸 Blood Group",
                                       ["A+","A-","B+","B-","AB+","AB-","O+","O-","Don't Know"],
                                       index=["A+","A-","B+","B-","AB+","AB-","O+","O-","Don't Know"].index(user.get("blood_group","Don't Know")) if user.get("blood_group") in ["A+","A-","B+","B-","AB+","AB-","O+","O-","Don't Know"] else 8)
            save = st.form_submit_button("💾 Save Changes", use_container_width=True)

        if save:
            update_profile(user["id"], full_name, str(dob), gender, blood_group)
            updated = get_user_by_id(user["id"])
            st.session_state.user = updated
            st.markdown('<div class="alert-success">✅ Profile updated successfully!</div>', unsafe_allow_html=True)
            import time; time.sleep(1)
            st.rerun()
