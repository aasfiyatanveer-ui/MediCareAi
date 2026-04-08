import streamlit as st

import sys, os
# Add root mm/ folder to path for all submodules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import streamlit as st
# ... rest of app.py
st.set_page_config(
    page_title="MediCare AI – Disease Prediction",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="collapsed",
)

from utils.styles import MAIN_CSS
from utils.db import init_db

init_db()
st.markdown(MAIN_CSS, unsafe_allow_html=True)

# ── Session defaults ──────────────────────────────────────────────────────────
for k, v in {
    "page": "home",
    "user": None,
    "reg_step": 1,
    "reg_data": {},
}.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Router ────────────────────────────────────────────────────────────────────
def nav(page):
    st.session_state.page = page
    st.rerun()

def top_bar():
    logged_in = st.session_state.user is not None
    name = st.session_state.user["full_name"].split()[0] if logged_in else ""
    cols = st.columns([1, 4, 1])
    with cols[0]:
        if st.button("🏥 Home", key="nav_home"):
            nav("home")
    with cols[1]:
        st.markdown(
            "<div style='text-align:center;font-size:1.5rem;font-weight:900;"
            "color:#0277bd;letter-spacing:-0.5px'>💊 MediCare <span style='color:#4fc3f7'>AI</span></div>",
            unsafe_allow_html=True,
        )
    with cols[2]:
        if logged_in:
            if st.button(f"👤 {name}", key="nav_profile"):
                nav("profile")
        else:
            if st.button("🔑 Login", key="nav_login"):
                nav("login")

# ── Page imports ──────────────────────────────────────────────────────────────
from pages.home_page   import render as home_page
from pages.login_page  import render as login_page
from pages.register_page import render as register_page
from pages.predict_page  import render as predict_page
from pages.history_page  import render as history_page
from pages.profile_page  import render as profile_page

# ── Render ────────────────────────────────────────────────────────────────────
top_bar()
st.markdown("<hr style='margin:4px 0 16px;border:none;border-top:2px solid #e3f2fd'>", unsafe_allow_html=True)

p = st.session_state.page
if   p == "home":     home_page()
elif p == "login":    login_page()
elif p == "register": register_page()
elif p == "predict":  predict_page()
elif p == "history":  history_page()
elif p == "profile":  profile_page()
else:                 home_page()
