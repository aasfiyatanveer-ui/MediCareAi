import sys
import os
import streamlit as st
import joblib, json
import numpy as np
sys.path.insert(0, r"C:\Users\HP\Desktop\FULLSTACK\mm")  # hardcoded absolute path
from datetime import datetime
from disease_info import DISEASE_INFO

MODEL_DIR = os.path.join(os.path.dirname(__file__), '..', 'model')


@st.cache_resource
def load_model():
    model  = joblib.load(os.path.join(MODEL_DIR, 'disease_model.pkl'))
    le     = joblib.load(os.path.join(MODEL_DIR, 'label_encoder.pkl'))
    syms   = joblib.load(os.path.join(MODEL_DIR, 'symptoms_list.pkl'))
    return model, le, syms

def render():
    def nav(p):
        st.session_state.page = p
        st.rerun()

    if "user" not in st.session_state or not st.session_state.user:
        st.markdown('<div class="alert-warning">⚠️ Please login to use the disease predictor!</div>', unsafe_allow_html=True)
        if st.button("🔑 Login Now"):
            nav("login")
        return

    user = st.session_state.user

    st.markdown("""
    <div style="background:linear-gradient(135deg,#e3f2fd,#fce4ec);border-radius:20px;
                padding:24px 28px;margin-bottom:20px;border:2px solid #b3e5fc;">
        <div style="font-size:1.7rem;font-weight:900;color:#0277bd;">🔬 AI Symptom Checker</div>
        <div style="color:#78909c;margin-top:4px;">
            Tell us how you're feeling and our AI will help identify possible conditions 💙
        </div>
    </div>
    """, unsafe_allow_html=True)

    try:
        model, le, SYMPTOMS = load_model()
    except Exception as e:
        st.markdown('<div class="alert-danger">❌ Model not trained yet! Please wait...</div>', unsafe_allow_html=True)
        if st.button("🔄 Train Model Now"):
            with st.spinner("Training AI model... this takes ~20 seconds 🤖"):
                try:
                    orig_dir = os.getcwd()
                    os.chdir(os.path.join(os.path.dirname(__file__), '..'))
                    import subprocess, sys
                    result = subprocess.run([sys.executable, 'model/train_model.py'],
                                           capture_output=True, text=True, timeout=120)
                    os.chdir(orig_dir)
                    if result.returncode == 0:
                        st.cache_resource.clear()
                        st.rerun()
                    else:
                        st.error(result.stderr)
                except Exception as ex:
                    st.error(str(ex))
        return

    # ── Tabs ──────────────────────────────────────────────────────────────────
    tab1, tab2 = st.tabs(["🤒 Symptoms & Vitals", "📊 Results"])

    with tab1:
        # Vitals
        st.markdown('<div class="section-header">🌡️ Your Vital Signs</div>', unsafe_allow_html=True)
        vc1, vc2, vc3, vc4 = st.columns(4)
        with vc1:
            temperature = st.number_input("🌡️ Temperature (°F)", min_value=95.0, max_value=107.0, value=98.6, step=0.1, format="%.1f")
        with vc2:
            weight = st.number_input("⚖️ Weight (kg)", min_value=1.0, max_value=300.0, value=65.0, step=0.5)
        with vc3:
            age = st.number_input("🎂 Age (years)", min_value=1, max_value=120, value=25)
        with vc4:
            gender = st.selectbox("🚻 Gender", ["Male", "Female", "Other"])

        # Temp feedback
        if temperature < 97.0:
            temp_class, temp_msg = "temp-low", "❄️ Low Temperature! Please keep warm."
        elif temperature > 99.5:
            temp_class, temp_msg = "temp-high", "🔥 Fever Detected! Stay hydrated."
        else:
            temp_class, temp_msg = "temp-normal", "✅ Normal Temperature! Great!"
        st.markdown(f"""
        <div style="background:white;border-radius:14px;padding:12px 20px;margin:8px 0;
                    box-shadow:0 2px 12px rgba(0,0,0,0.06);display:flex;align-items:center;gap:12px;">
            <span class="temp-display {temp_class}">{temperature}°F</span>
            <span style="font-weight:700;color:#37474f;">{temp_msg}</span>
        </div>
        """, unsafe_allow_html=True)

        # BMI
        height_cm = st.number_input("📏 Height (cm)", min_value=50.0, max_value=250.0, value=170.0, step=0.5)
        bmi = weight / ((height_cm / 100) ** 2)
        if bmi < 18.5:
            bmi_cat, bmi_col = "Underweight 😟", "#1e88e5"
        elif bmi < 25:
            bmi_cat, bmi_col = "Normal Weight ✅", "#43a047"
        elif bmi < 30:
            bmi_cat, bmi_col = "Overweight ⚠️", "#fb8c00"
        else:
            bmi_cat, bmi_col = "Obese 🔴", "#e53935"

        mc1, mc2, mc3 = st.columns(3)
        with mc1:
            st.markdown(f'<div class="metric-card"><div class="metric-val">{bmi:.1f}</div><div class="metric-label">BMI Score</div></div>', unsafe_allow_html=True)
        with mc2:
            st.markdown(f'<div class="metric-card"><div class="metric-val" style="color:{bmi_col};font-size:1rem;">{bmi_cat}</div><div class="metric-label">BMI Category</div></div>', unsafe_allow_html=True)
        with mc3:
            st.markdown(f'<div class="metric-card"><div class="metric-val">{weight}kg</div><div class="metric-label">Body Weight</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown('<div class="section-header">🤒 Select Your Symptoms</div>', unsafe_allow_html=True)
        st.markdown('<div class="alert-info">💡 Tip: Select ALL symptoms you are currently experiencing for the most accurate prediction!</div>', unsafe_allow_html=True)

        # Group symptoms by category
        SYMPTOM_GROUPS = {
            "🤒 Fever & General": ['high_fever','mild_fever','chills','shivering','sweating','fatigue','malaise','lethargy','weakness_in_limbs','muscle_weakness','weight_loss','weight_gain','dehydration'],
            "🤧 Head & Respiratory": ['headache','cough','continuous_sneezing','breathlessness','congestion','runny_nose','sinus_pressure','phlegm','mucoid_sputum','rusty_sputum','blood_in_sputum','throat_irritation','loss_of_smell','patches_in_throat'],
            "🫀 Chest & Heart": ['chest_pain','fast_heart_rate','palpitations','breathlessness'],
            "🍽️ Stomach & Digestion": ['nausea','vomiting','stomach_pain','abdominal_pain','indigestion','acidity','constipation','diarrhoea','loss_of_appetite','passage_of_gases','belly_pain','swelling_of_stomach','distention_of_abdomen','stomach_bleeding'],
            "🦴 Joints & Muscles": ['joint_pain','muscle_pain','neck_pain','back_pain','knee_pain','hip_joint_pain','swelling_joints','movement_stiffness','muscle_wasting','cramps','painful_walking'],
            "🧴 Skin": ['itching','skin_rash','nodal_skin_eruptions','yellowish_skin','red_spots_over_body','dischromic_patches','pus_filled_pimples','blackheads','scurring','skin_peeling','silver_like_dusting','blister','red_sore_around_nose','yellow_crust_ooze'],
            "👁️ Eyes & Vision": ['redness_of_eyes','yellowing_of_eyes','blurred_and_distorted_vision','visual_disturbances','watering_from_eyes','pain_behind_the_eyes','sunken_eyes','puffy_face_and_eyes'],
            "🧠 Neuro & Mental": ['dizziness','headache','loss_of_balance','unsteadiness','spinning_movements','slurred_speech','weakness_of_one_body_side','altered_sensorium','depression','anxiety','mood_swings','irritability','lack_of_concentration','restlessness'],
            "💛 Liver & Kidney": ['dark_urine','yellow_urine','acute_liver_failure','jaundice','burning_micturition','bladder_discomfort','foul_smell_of_urine','continuous_feel_of_urine','spotting_urination'],
            "🔬 Other": ['irregular_sugar_level','excessive_hunger','increased_appetite','polyuria','cold_hands_and_feets','enlarged_thyroid','brittle_nails','swollen_extremeties','swollen_blood_vessels','swollen_legs','prominent_veins_on_calf','obesity','bruising','family_history','history_of_alcohol_consumption','receiving_blood_transfusion','receiving_unsterile_injections','toxic_look_(typhos)','coma','extra_marital_contacts','abnormal_menstruation','drying_and_tingling_lips','internal_itching','pain_in_anal_region','pain_during_bowel_movements','bloody_stool','irritation_in_anus']
        }

        selected_symptoms = []
        for group_name, group_syms in SYMPTOM_GROUPS.items():
            valid_syms = [s for s in group_syms if s in SYMPTOMS]
            if not valid_syms:
                continue
            with st.expander(f"{group_name} ({len(valid_syms)} symptoms)", expanded=False):
                cols = st.columns(3)
                for i, sym in enumerate(valid_syms):
                    with cols[i % 3]:
                        label = sym.replace('_', ' ').title()
                        if st.checkbox(label, key=f"sym_{sym}"):
                            selected_symptoms.append(sym)

        st.markdown("<br>", unsafe_allow_html=True)
        if selected_symptoms:
            st.markdown(f"""
            <div class="alert-success">
                ✅ <strong>{len(selected_symptoms)} symptoms selected:</strong>
                {', '.join([s.replace('_',' ').title() for s in selected_symptoms])}
            </div>
            """, unsafe_allow_html=True)

        extra_notes = st.text_area("📝 Any additional notes? (Optional)", placeholder="E.g. symptoms started 3 days ago, getting worse at night...", height=80)

        st.markdown("<br>", unsafe_allow_html=True)
        col_a, col_b = st.columns([3, 1])
        with col_a:
            predict_btn = st.button("🔬 Analyze My Symptoms with AI!", use_container_width=True)
        with col_b:
            clear_btn = st.button("🔄 Reset All", use_container_width=True)

        if clear_btn:
            for k in list(st.session_state.keys()):
                if k.startswith("sym_"):
                    del st.session_state[k]
            st.rerun()

        if predict_btn:
            if len(selected_symptoms) < 2:
                st.markdown('<div class="alert-warning">⚠️ Please select at least 2 symptoms for accurate prediction!</div>', unsafe_allow_html=True)
            else:
                with st.spinner("🤖 Our AI is analyzing your symptoms..."):
                    import time; time.sleep(1.5)
                    input_vec = np.zeros(len(SYMPTOMS))
                    for s in selected_symptoms:
                        if s in SYMPTOMS:
                            input_vec[SYMPTOMS.index(s)] = 1
                    proba = model.predict_proba([input_vec])[0]
                    top5_idx = np.argsort(proba)[::-1][:5]
                    top5 = [(le.classes_[i], float(proba[i])) for i in top5_idx]
                    disease, confidence = top5[0]

                    from utils.db import save_prediction
                    save_prediction(
                        user["id"], selected_symptoms, temperature, weight,
                        age, gender, disease, round(confidence * 100, 1), extra_notes
                    )
                    st.session_state["last_result"] = {
                        "disease": disease, "confidence": confidence,
                        "top5": top5, "symptoms": selected_symptoms,
                        "temperature": temperature, "weight": weight,
                        "age": age, "gender": gender, "bmi": bmi
                    }
                    st.success("✅ Analysis complete! Check the Results tab →")
                    st.rerun()

    # ── Results tab ───────────────────────────────────────────────────────────
    with tab2:
        result = st.session_state.get("last_result")
        if not result:
            st.markdown("""
            <div style="text-align:center;padding:60px 20px;">
                <div style="font-size:4rem">🔬</div>
                <div style="font-size:1.3rem;font-weight:700;color:#90a4ae;">
                    No results yet! Complete the Symptoms form first.
                </div>
            </div>
            """, unsafe_allow_html=True)
            return

        disease = result["disease"]
        confidence = result["confidence"]
        top5 = result["top5"]

        from data.disease_info import DISEASE_INFO
        info = DISEASE_INFO.get(disease, {})
        emoji = info.get("emoji", "🏥")
        severity = info.get("severity", "Unknown")
        conf_pct = round(confidence * 100, 1)

        # Severity badge
        sev_lower = severity.lower()
        if "critical" in sev_lower:
            badge_cls = "badge-critical"
        elif "severe" in sev_lower:
            badge_cls = "badge-severe"
        elif "moderate" in sev_lower:
            badge_cls = "badge-moderate"
        else:
            badge_cls = "badge-mild"

        # Main result
        st.markdown(f"""
        <div class="disease-result">
            <div style="display:flex;align-items:center;gap:16px;flex-wrap:wrap;">
                <div class="disease-emoji">{emoji}</div>
                <div>
                    <div class="disease-name">{disease}</div>
                    <span class="badge {badge_cls}">⚠️ {severity}</span>
                </div>
                <div style="margin-left:auto;text-align:center;">
                    <div style="font-size:2.5rem;font-weight:900;color:#0277bd;">{conf_pct}%</div>
                    <div style="font-size:.8rem;color:#78909c;font-weight:600;">AI Confidence</div>
                </div>
            </div>
            <div style="margin-top:14px;">
                <div style="font-size:.85rem;color:#78909c;font-weight:600;margin-bottom:4px;">Confidence Level</div>
                <div class="confidence-bar">
                    <div class="confidence-fill" style="width:{conf_pct}%"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        if severity == "Critical - Emergency":
            st.markdown("""
            <div class="alert-danger" style="font-size:1.1rem;">
                🚨 <strong>EMERGENCY!</strong> Please call emergency services or go to the nearest hospital IMMEDIATELY!
                📞 Emergency: 112 | Ambulance: 108
            </div>
            """, unsafe_allow_html=True)

        # Vitals summary
        st.markdown('<div class="section-header">📊 Your Vitals Summary</div>', unsafe_allow_html=True)
        vc1, vc2, vc3, vc4 = st.columns(4)
        for col, (val, label, icon) in zip(
            [vc1, vc2, vc3, vc4],
            [(f"{result['temperature']}°F", "Temperature", "🌡️"),
             (f"{result['weight']} kg", "Weight", "⚖️"),
             (f"{result['age']} yrs", "Age", "🎂"),
             (f"{result['bmi']:.1f}", "BMI", "📏")]
        ):
            with col:
                st.markdown(f'<div class="metric-card"><div class="metric-val">{val}</div><div class="metric-label">{icon} {label}</div></div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)

        # Description
        if info.get("description"):
            st.markdown(f"""
            <div class="card">
                <div class="section-header">📖 What is {disease}?</div>
                <div style="color:#37474f;line-height:1.7;font-size:.98rem;">{info['description']}</div>
            </div>
            """, unsafe_allow_html=True)

        # Info columns
        col_l, col_r = st.columns(2)

        with col_l:
            if info.get("causes"):
                st.markdown('<div class="section-header">🔍 Causes</div>', unsafe_allow_html=True)
                st.markdown('<div class="card">', unsafe_allow_html=True)
                for c in info["causes"]:
                    st.markdown(f"🔸 {c}")
                st.markdown('</div>', unsafe_allow_html=True)

            if info.get("prevention"):
                st.markdown('<div class="section-header">🛡️ Prevention Tips</div>', unsafe_allow_html=True)
                st.markdown('<div class="card">', unsafe_allow_html=True)
                for p in info["prevention"]:
                    st.markdown(f"✅ {p}")
                st.markdown('</div>', unsafe_allow_html=True)

        with col_r:
            if info.get("medications"):
                st.markdown('<div class="section-header">💊 Medications</div>', unsafe_allow_html=True)
                st.markdown('<div class="card">', unsafe_allow_html=True)
                for m in info["medications"]:
                    st.markdown(f"💊 {m}")
                st.markdown("""
                <div style="background:#fff3e0;border-radius:10px;padding:10px;margin-top:10px;
                            font-size:0.82rem;color:#e65100;">
                    ⚠️ Always consult a doctor before taking any medication!
                </div>
                """, unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)

            if info.get("doctor"):
                st.markdown('<div class="section-header">👨‍⚕️ Whom to Approach?</div>', unsafe_allow_html=True)
                st.markdown(f"""
                <div class="card" style="background:linear-gradient(135deg,#e3f2fd,#e8f5e9);
                                          border:2px solid #81d4fa;">
                    <div style="font-size:2rem;margin-bottom:8px;">🏥</div>
                    <div style="font-size:1.1rem;font-weight:800;color:#0277bd;">{info['doctor']}</div>
                    <div style="color:#78909c;font-size:.85rem;margin-top:6px;">
                        Book an appointment as soon as possible for proper diagnosis and treatment.
                    </div>
                </div>
                """, unsafe_allow_html=True)

        # Top 5 predictions
        st.markdown('<div class="section-header">🎯 Top 5 Possible Conditions</div>', unsafe_allow_html=True)
        st.markdown('<div class="card">', unsafe_allow_html=True)
        for i, (d, p) in enumerate(top5):
            pct = round(p * 100, 1)
            color = "#4fc3f7" if i == 0 else "#b0bec5"
            info2 = DISEASE_INFO.get(d, {})
            emoji2 = info2.get("emoji", "🏥")
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:10px;margin:8px 0;">
                <span style="font-size:1.4rem">{emoji2}</span>
                <div style="flex:1">
                    <div style="font-weight:700;color:#37474f;">
                        {'🥇' if i==0 else f'#{i+1}'} {d}
                    </div>
                    <div style="background:#f0f0f0;border-radius:8px;height:10px;margin-top:4px;">
                        <div style="width:{pct}%;height:100%;border-radius:8px;background:{color};"></div>
                    </div>
                </div>
                <span style="font-weight:800;color:{color};min-width:45px;">{pct}%</span>
            </div>
            """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        c1, c2 = st.columns(2)
        with c1:
            if st.button("📋 View Health History", use_container_width=True):
                nav("history")
        with c2:
            if st.button("🔄 Check Again", use_container_width=True):
                st.session_state.pop("last_result", None)
                for k in list(st.session_state.keys()):
                    if k.startswith("sym_"):
                        del st.session_state[k]
                st.rerun()

        st.markdown("""
        <div class="alert-warning" style="margin-top:16px;">
            ⚠️ <strong>Disclaimer:</strong> This AI prediction is for informational purposes only.
            It is NOT a medical diagnosis. Please consult a qualified doctor for proper evaluation and treatment.
        </div>
        """, unsafe_allow_html=True)
