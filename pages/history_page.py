
import sys, os

# This tells Python: also look in the mm/ root folder for modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import json
from datetime import datetime
from utils.db import get_user_history
from disease_info import DISEASE_INFO
def nav(p):
    st.session_state.page = p
    st.rerun()

def render():                               # ← wrap everything in render()
    if not st.session_state.get("user"):   # ← moved outside nav()
        st.markdown('<div class="alert-warning">⚠️ Please login to view your health history!</div>', unsafe_allow_html=True)
        if st.button("🔑 Login"):
            nav("login")
        return

    user = st.session_state.user
    st.markdown("""
    <div style="background:linear-gradient(135deg,#e3f2fd,#f3e5f5);border-radius:20px;
                padding:24px 28px;margin-bottom:20px;border:2px solid #b3e5fc;">
        <div style="font-size:1.7rem;font-weight:900;color:#0277bd;">📋 My Health History</div>
        <div style="color:#78909c;margin-top:4px;">All your previous symptom checks in one place 💙</div>
    </div>
    """, unsafe_allow_html=True)

    history = get_user_history(user["id"], limit=30)

    if not history:
        st.markdown("""
        <div style="text-align:center;padding:60px 20px;background:white;border-radius:20px;">
            <div style="font-size:4rem">📭</div>
            <div style="font-size:1.3rem;font-weight:700;color:#90a4ae;">No history yet!</div>
            <div style="color:#b0bec5;margin-top:8px;">Start by checking your symptoms.</div>
        </div>
        """, unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("🔬 Check Symptoms Now", use_container_width=True):
            nav("predict")
        return

    # Summary stats
    st.markdown('<div class="section-header">📊 Your Health Stats</div>', unsafe_allow_html=True)
    diseases = [h["predicted_disease"] for h in history]
    unique_diseases = list(set(diseases))
    most_common = max(set(diseases), key=diseases.count)
    info_mc = DISEASE_INFO.get(most_common, {})

    sc1, sc2, sc3 = st.columns(3)
    with sc1:
        st.markdown(f'<div class="metric-card"><div class="metric-val">{len(history)}</div><div class="metric-label">🔬 Total Checks</div></div>', unsafe_allow_html=True)
    with sc2:
        st.markdown(f'<div class="metric-card"><div class="metric-val">{len(unique_diseases)}</div><div class="metric-label">🏥 Unique Conditions</div></div>', unsafe_allow_html=True)
    with sc3:
        st.markdown(f'<div class="metric-card"><div class="metric-val" style="font-size:1rem;">{info_mc.get("emoji","🏥")} {most_common}</div><div class="metric-label">📌 Most Frequent</div></div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">📅 Recent Checks</div>', unsafe_allow_html=True)

    for h in history:
        info = DISEASE_INFO.get(h["predicted_disease"], {})
        emoji = info.get("emoji", "🏥")
        severity = info.get("severity", "Unknown")
        symptoms_list = json.loads(h["symptoms"]) if h["symptoms"] else []
        try:
            dt = datetime.fromisoformat(h["created_at"])
            date_str = dt.strftime("%d %b %Y, %I:%M %p")
        except:
            date_str = h["created_at"]

        sev_lower = severity.lower()
        if "critical" in sev_lower:
            sev_color = "#e53935"
        elif "severe" in sev_lower:
            sev_color = "#fb8c00"
        elif "moderate" in sev_lower:
            sev_color = "#f9a825"
        else:
            sev_color = "#43a047"

        conf_pct = round(float(h.get("confidence", 0)), 1)

        with st.expander(f"{emoji} {h['predicted_disease']}  —  {date_str}", expanded=False):
            c1, c2 = st.columns(2)
            with c1:
                st.markdown(f"""
                <div style="padding:12px;background:#f0f8ff;border-radius:12px;margin-bottom:8px;">
                    <div style="font-weight:800;color:#0277bd;font-size:1.05rem;">{emoji} {h['predicted_disease']}</div>
                    <div style="margin-top:6px;">
                        <span style="color:{sev_color};font-weight:700;font-size:.85rem;">⚠️ {severity}</span>
                        &nbsp;&nbsp;
                        <span style="color:#4fc3f7;font-weight:700;">🎯 {conf_pct}% confidence</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.markdown("**📅 Date & Time:**")
                st.write(date_str)

                if h.get("temperature"):
                    st.markdown(f"**🌡️ Temperature:** {h['temperature']}°F")
                if h.get("weight"):
                    st.markdown(f"**⚖️ Weight:** {h['weight']} kg")
                if h.get("age"):
                    st.markdown(f"**🎂 Age:** {h['age']} years")
                if h.get("gender"):
                    st.markdown(f"**🚻 Gender:** {h['gender']}")

            with c2:
                if symptoms_list:
                    st.markdown("**🤒 Symptoms Reported:**")
                    pills_html = "".join(
                        f'<span class="pill">{s.replace("_"," ").title()}</span>'
                        for s in symptoms_list[:12]
                    )
                    if len(symptoms_list) > 12:
                        pills_html += f'<span class="pill pill-orange">+{len(symptoms_list)-12} more</span>'
                    st.markdown(pills_html, unsafe_allow_html=True)

                if info.get("doctor"):
                    st.markdown(f"<br>**👨‍⚕️ Recommended:** {info['doctor']}", unsafe_allow_html=True)

            if h.get("extra_notes"):
                st.markdown(f"""
                <div style="background:#fff8e1;border-radius:10px;padding:10px;margin-top:8px;">
                    <strong>📝 Your Notes:</strong> {h['extra_notes']}
                </div>
                """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("🔬 New Symptom Check", use_container_width=True):
        nav("predict")
