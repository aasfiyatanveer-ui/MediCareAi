MAIN_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Poppins:wght@400;500;600;700&display=swap');

/* ── Global ── */
html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
}
.stApp {
    background: linear-gradient(135deg, #f0f8ff 0%, #e8f5f9 40%, #fce4ec 100%);
    min-height: 100vh;
}
.block-container {
    padding-top: 1.5rem !important;
    max-width: 1100px;
}

/* ── Hide default streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Top nav bar ── */
.top-nav {
    background: linear-gradient(90deg, #4fc3f7 0%, #81d4fa 50%, #b3e5fc 100%);
    border-radius: 20px;
    padding: 12px 30px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 20px;
    box-shadow: 0 4px 20px rgba(79,195,247,0.35);
}
.nav-brand {
    font-size: 1.7rem;
    font-weight: 900;
    color: white;
    text-shadow: 0 2px 8px rgba(0,0,0,0.15);
    letter-spacing: -0.5px;
}
.nav-brand span { color: #fff176; }

/* ── Hero banner ── */
.hero-banner {
    background: linear-gradient(135deg, #4fc3f7 0%, #ce93d8 100%);
    border-radius: 24px;
    padding: 40px 36px;
    text-align: center;
    margin-bottom: 28px;
    box-shadow: 0 8px 32px rgba(79,195,247,0.3);
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '';
    position: absolute; top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 60%);
    animation: shimmer 4s ease-in-out infinite;
}
@keyframes shimmer { 0%,100%{transform:translate(0,0)} 50%{transform:translate(10px,-10px)} }
.hero-title {
    font-size: 2.4rem; font-weight: 900; color: white;
    text-shadow: 0 2px 12px rgba(0,0,0,0.2);
    margin-bottom: 8px;
}
.hero-sub {
    font-size: 1.1rem; color: rgba(255,255,255,0.92);
    font-weight: 600;
}

/* ── Cards ── */
.card {
    background: white;
    border-radius: 20px;
    padding: 24px;
    margin: 10px 0;
    box-shadow: 0 4px 20px rgba(0,0,0,0.07);
    border: 1.5px solid rgba(79,195,247,0.15);
    transition: transform .2s, box-shadow .2s;
}
.card:hover {
    transform: translateY(-3px);
    box-shadow: 0 8px 32px rgba(79,195,247,0.2);
}

/* ── Feature icon cards ── */
.feat-card {
    background: white;
    border-radius: 18px;
    padding: 22px 16px;
    text-align: center;
    box-shadow: 0 4px 16px rgba(0,0,0,0.06);
    border: 2px solid transparent;
    transition: all .25s;
}
.feat-card:hover {
    border-color: #4fc3f7;
    transform: translateY(-4px);
}
.feat-icon { font-size: 3rem; margin-bottom: 8px; }
.feat-title { font-size: 1rem; font-weight: 700; color: #0277bd; }
.feat-desc  { font-size: 0.82rem; color: #78909c; margin-top: 4px; }

/* ── Auth form ── */
.auth-container {
    background: white;
    border-radius: 28px;
    padding: 40px 36px;
    max-width: 480px;
    margin: 0 auto;
    box-shadow: 0 8px 40px rgba(79,195,247,0.18);
    border: 2px solid rgba(79,195,247,0.12);
}
.auth-logo { font-size: 4rem; text-align: center; margin-bottom: 8px; }
.auth-title {
    font-size: 1.8rem; font-weight: 900;
    text-align: center; color: #0277bd;
    margin-bottom: 4px;
}
.auth-sub {
    text-align: center; color: #90a4ae;
    font-size: .9rem; margin-bottom: 24px;
}

/* ── Streamlit input overrides ── */
.stTextInput>div>div>input,
.stSelectbox>div>div>div,
.stNumberInput>div>div>input,
.stDateInput>div>div>input {
    border-radius: 12px !important;
    border: 2px solid #b3e5fc !important;
    padding: 10px 14px !important;
    font-size: 1rem !important;
    font-family: 'Nunito', sans-serif !important;
    transition: border-color .2s !important;
}
.stTextInput>div>div>input:focus,
.stNumberInput>div>div>input:focus {
    border-color: #4fc3f7 !important;
    box-shadow: 0 0 0 3px rgba(79,195,247,0.18) !important;
}

/* ── Buttons ── */
.stButton>button {
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-size: 1rem !important;
    padding: 10px 24px !important;
    font-family: 'Nunito', sans-serif !important;
    transition: all .2s !important;
}
.stButton>button[kind="primary"],
.stButton>button:first-child {
    background: linear-gradient(135deg, #4fc3f7 0%, #29b6f6 100%) !important;
    color: white !important; border: none !important;
    box-shadow: 0 4px 14px rgba(79,195,247,0.4) !important;
}
.stButton>button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 20px rgba(79,195,247,0.5) !important;
}

/* ── Disease result card ── */
.disease-result {
    background: linear-gradient(135deg, #e3f2fd 0%, #fce4ec 100%);
    border-radius: 24px;
    padding: 32px;
    border: 3px solid #81d4fa;
    margin: 20px 0;
    position: relative;
    overflow: hidden;
}
.disease-name {
    font-size: 2rem; font-weight: 900; color: #0277bd;
    margin-bottom: 4px;
}
.disease-emoji { font-size: 3.5rem; }
.confidence-bar {
    background: #e0f7fa; border-radius: 12px;
    height: 16px; width: 100%; margin: 12px 0;
    overflow: hidden;
}
.confidence-fill {
    height: 100%; border-radius: 12px;
    background: linear-gradient(90deg, #4fc3f7, #26c6da);
    transition: width .8s ease;
}

/* ── Info pills ── */
.pill {
    display: inline-block;
    background: #e3f2fd;
    color: #0277bd;
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.85rem;
    font-weight: 700;
    margin: 3px;
}
.pill-green { background: #e8f5e9; color: #2e7d32; }
.pill-red   { background: #fce4ec; color: #c62828; }
.pill-orange{ background: #fff3e0; color: #e65100; }

/* ── Section header ── */
.section-header {
    font-size: 1.3rem; font-weight: 800; color: #0277bd;
    margin: 20px 0 10px; display: flex; align-items: center; gap: 8px;
}

/* ── Symptom checkboxes grid ── */
.symptom-chip {
    background: #f0f8ff;
    border-radius: 12px;
    padding: 6px 12px;
    font-size: 0.85rem;
    border: 2px solid #b3e5fc;
    cursor: pointer;
    transition: all .2s;
    display: inline-block;
    margin: 3px;
}
.symptom-chip.active {
    background: #4fc3f7;
    color: white;
    border-color: #4fc3f7;
}

/* ── History card ── */
.hist-card {
    background: white; border-radius: 16px;
    padding: 16px 20px; margin: 8px 0;
    border-left: 5px solid #4fc3f7;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    display: flex; align-items: center; gap: 14px;
}
.hist-emoji { font-size: 2rem; }
.hist-disease { font-weight: 800; color: #0277bd; font-size: 1.05rem; }
.hist-date { font-size: 0.8rem; color: #90a4ae; }

/* ── Profile avatar ── */
.profile-avatar {
    width: 110px; height: 110px;
    border-radius: 50%;
    background: linear-gradient(135deg, #4fc3f7, #ce93d8);
    display: flex; align-items: center; justify-content: center;
    font-size: 3.5rem;
    box-shadow: 0 6px 24px rgba(79,195,247,0.4);
    margin: 0 auto 16px;
}

/* ── Severity badge ── */
.badge {
    border-radius: 20px; padding: 4px 16px;
    font-weight: 700; font-size: 0.85rem;
    display: inline-block; margin-top: 6px;
}
.badge-mild   { background: #e8f5e9; color: #2e7d32; }
.badge-moderate { background: #fff3e0; color: #e65100; }
.badge-severe { background: #fce4ec; color: #c62828; }
.badge-critical { background: #ff1744; color: white; animation: pulse 1s infinite; }
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.7} }

/* ── Step indicator ── */
.step-bar {
    display: flex; align-items: center;
    justify-content: center; gap: 8px;
    margin: 20px 0;
}
.step-dot {
    width: 36px; height: 36px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-weight: 800; font-size: 0.9rem;
}
.step-active { background: #4fc3f7; color: white; box-shadow: 0 3px 12px rgba(79,195,247,0.5); }
.step-done   { background: #a5d6a7; color: white; }
.step-inactive { background: #e0e0e0; color: #9e9e9e; }
.step-line { height: 3px; width: 40px; border-radius: 2px; }
.step-line-done { background: #a5d6a7; }
.step-line-inactive { background: #e0e0e0; }

/* ── OTP input ── */
.otp-box {
    text-align: center;
    background: #f0f8ff;
    border-radius: 16px;
    padding: 20px;
    border: 2px dashed #4fc3f7;
    margin: 16px 0;
}

/* ── Temperature widget ── */
.temp-display {
    font-size: 3rem; font-weight: 900;
    text-align: center;
}
.temp-normal { color: #43a047; }
.temp-low    { color: #1e88e5; }
.temp-high   { color: #e53935; }

/* ── Metric cards ── */
.metric-row {
    display: flex; gap: 12px; flex-wrap: wrap;
    margin: 12px 0;
}
.metric-card {
    flex: 1; min-width: 120px;
    background: white; border-radius: 16px;
    padding: 14px 16px; text-align: center;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
.metric-val { font-size: 1.6rem; font-weight: 900; color: #0277bd; }
.metric-label { font-size: 0.78rem; color: #90a4ae; font-weight: 600; }

/* ── Alert boxes ── */
.alert-info {
    background: #e3f2fd; border-left: 4px solid #2196f3;
    border-radius: 0 12px 12px 0; padding: 12px 16px;
    color: #0d47a1; font-weight: 600; margin: 10px 0;
}
.alert-success {
    background: #e8f5e9; border-left: 4px solid #4caf50;
    border-radius: 0 12px 12px 0; padding: 12px 16px;
    color: #1b5e20; font-weight: 600; margin: 10px 0;
}
.alert-warning {
    background: #fff8e1; border-left: 4px solid #ff9800;
    border-radius: 0 12px 12px 0; padding: 12px 16px;
    color: #e65100; font-weight: 600; margin: 10px 0;
}
.alert-danger {
    background: #fce4ec; border-left: 4px solid #f44336;
    border-radius: 0 12px 12px 0; padding: 12px 16px;
    color: #b71c1c; font-weight: 700; margin: 10px 0;
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] {
    gap: 8px; background: transparent;
}
.stTabs [data-baseweb="tab"] {
    border-radius: 12px 12px 0 0 !important;
    font-weight: 700 !important;
    padding: 10px 20px !important;
    font-family: 'Nunito', sans-serif !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #4fc3f7, #29b6f6) !important;
    color: white !important;
}

/* Responsive */
@media (max-width: 600px) {
    .hero-title { font-size: 1.6rem; }
    .auth-container { padding: 24px 16px; }
    .disease-name { font-size: 1.5rem; }
}
</style>
"""

