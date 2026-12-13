"""
FitPulse - Personal BMI & Wellness Dashboard
Buildathon 2 Streamlit project
"""

import pandas as pd
import streamlit as st


def get_bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight", "#F59E0B", "Build strength", "Add balanced calories and regular protein-rich meals."
    if bmi < 25:
        return "Healthy", "#10B981", "Maintain", "Great range. Protect it with balanced food and regular movement."
    if bmi < 30:
        return "Above range", "#F97316", "Rebalance", "Use small habits: daily walks, better portions and consistent sleep."
    return "High range", "#EF4444", "Seek support", "Consider a personalized plan with a qualified healthcare professional."


def get_wellness_plan(activity, goal):
    activity_minutes = {"Light": 20, "Moderate": 40, "Active": 60}
    hydration = {"Light": 2.0, "Moderate": 2.5, "Active": 3.0}
    goal_text = {
        "Improve fitness": "Mix brisk walking, stretching and 2 strength sessions each week.",
        "Lose weight": "Aim for a small calorie deficit, daily movement and regular protein.",
        "Gain healthy weight": "Use nutrient-dense meals, strength training and enough sleep.",
        "Maintain health": "Keep consistent sleep, balanced meals and active weekends.",
    }
    return activity_minutes[activity], hydration[activity], goal_text[goal]


st.set_page_config(
    page_title="FitPulse",
    page_icon="pulse",
    layout="wide",
)

st.markdown(
    """
    <style>
    .main { background: #EEF2F7; }
    html, body, [class*="css"] {
        color: #111827;
        font-size: 17px;
    }
    h1, h2, h3, label, .stMarkdown, [data-testid="stMetricLabel"] {
        color: #111827 !important;
    }
    h1 { font-size: 38px !important; }
    h2 { font-size: 30px !important; }
    h3 { font-size: 23px !important; }
    [data-testid="stMetric"] {
        background: white;
        border: 1px solid #CBD5E1;
        box-shadow: 0 4px 14px rgba(15, 23, 42, 0.07);
        border-radius: 16px;
        padding: 16px;
    }
    [data-testid="stMetricValue"] {
        color: #0F172A;
        font-size: 34px;
    }
    [data-testid="stMetricLabel"] {
        font-size: 16px;
        font-weight: 700;
    }
    [data-testid="stSidebar"] {
        background: #E7EDF5;
        border-right: 1px solid #CBD5E1;
    }
    .hero {
        background: linear-gradient(135deg, #312E81 0%, #4F46E5 58%, #0EA5A8 100%);
        color: white;
        border-radius: 22px;
        padding: 28px 32px;
        margin-bottom: 18px;
        box-shadow: 0 10px 24px rgba(49, 46, 129, 0.18);
    }
    .hero h1 { margin: 0; color: white; font-size: 38px; }
    .hero p { margin: 8px 0 0; color: #DBEAFE; font-size: 17px; }
    </style>
    """,
    unsafe_allow_html=True,
)

if "history" not in st.session_state:
    st.session_state.history = []

with st.sidebar:
    st.markdown("# FitPulse")
    st.caption("Your personal wellness snapshot")
    st.divider()
    st.markdown("**BMI guide**")
    st.markdown(
        """
        | Range | Meaning |
        |---|---|
        | Below 18.5 | Underweight |
        | 18.5-24.9 | Healthy |
        | 25.0-29.9 | Above range |
        | 30.0+ | High range |
        """
    )
    st.caption("BMI is a general screening tool, not a medical diagnosis.")

st.markdown(
    """
    <div class="hero">
        <h1>FitPulse Dashboard</h1>
        <p>Turn height and weight into a clear, personal wellness action plan.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

left, right = st.columns([1, 1], gap="large")

with left:
    st.subheader("1. About you")
    name = st.text_input("Name", placeholder="Example: Arun")
    age = st.number_input("Age", min_value=13, max_value=100, value=21)

    gender = st.selectbox("Gender", ["Female", "Male", "Prefer not to say"])
    goal = st.selectbox(
        "My main goal",
        ["Improve fitness", "Lose weight", "Gain healthy weight", "Maintain health"],
    )

with right:
    st.subheader("2. Your measurements")
    unit = st.radio("Height unit", ["Centimetres", "Feet & inches"], horizontal=True)

    if unit == "Centimetres":
        height_cm = st.slider("Height", 100, 250, 170)
    else:
        feet_col, inch_col = st.columns(2)
        feet = feet_col.number_input("Feet", 3, 8, 5)
        inches = inch_col.number_input("Inches", 0, 11, 7)
        height_cm = (feet * 12 + inches) * 2.54

    weight_unit = st.radio("Weight unit", ["Kilograms", "Pounds"], horizontal=True)
    if weight_unit == "Kilograms":
        weight_kg = st.slider("Weight", 20.0, 200.0, 65.0, 0.5)
    else:
        weight_lb = st.slider("Weight", 44.0, 440.0, 143.0, 1.0)
        weight_kg = weight_lb * 0.45359237

    activity = st.select_slider(
        "Daily activity",
        options=["Light", "Moderate", "Active"],
        value="Moderate",
    )

st.markdown("---")
button_col, reset_col = st.columns([1, 4])
with button_col:
    analyze = st.button("Create my report", type="primary", use_container_width=True)
with reset_col:
    reset = st.button("Clear report history", use_container_width=True)

if reset:
    st.session_state.history = []
    st.toast("Report history cleared")

if analyze:
    if not name.strip():
        st.warning("Enter your name to personalise the report.")
    else:
        height_m = height_cm / 100
        bmi = weight_kg / (height_m * height_m)
        category, color, focus, tip = get_bmi_category(bmi)
        activity_minutes, hydration, goal_plan = get_wellness_plan(activity, goal)

        ideal_low = 18.5 * height_m * height_m
        ideal_high = 24.9 * height_m * height_m

        st.subheader(f"{name.strip()}'s wellness snapshot")
        metric1, metric2, metric3, metric4 = st.columns(4)
        metric1.metric("BMI", f"{bmi:.1f}")
        metric2.metric("Status", category)
        metric3.metric("Healthy weight range", f"{ideal_low:.1f}-{ideal_high:.1f} kg")
        metric4.metric("Suggested hydration", f"{hydration:.1f} L/day")

        st.markdown(
            f"""
            <div style="background:{color}18;border-left:6px solid {color};
            border-radius:12px;padding:16px;margin:10px 0;">
            <strong style="color:{color};">{focus}</strong>
            <p style="margin:6px 0 0;">{tip}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        plan_col, range_col = st.columns([1, 1], gap="large")
        with plan_col:
            st.markdown("### Your 7-day starting plan")
            st.progress(min(activity_minutes / 60, 1.0), text=f"{activity_minutes} active minutes per day")
            st.write(f"- {goal_plan}")
            st.write("- Take the stairs or walk for 10 minutes after meals.")
            st.write("- Keep a regular sleep schedule of 7-9 hours.")

        with range_col:
            st.markdown("### BMI visual guide")
            bmi_chart = pd.DataFrame(
                {
                    "BMI range": ["Underweight", "Healthy", "Above range", "High range"],
                    "Boundary": [18.5, 25.0, 30.0, 35.0],
                    "Your BMI": [bmi, bmi, bmi, bmi],
                }
            )
            st.bar_chart(bmi_chart.set_index("BMI range")[["Boundary", "Your BMI"]])

        record = {
            "Name": name.strip(),
            "Age": age,
            "Goal": goal,
            "Height (cm)": round(height_cm, 1),
            "Weight (kg)": round(weight_kg, 1),
            "BMI": round(bmi, 1),
            "Status": category,
        }
        st.session_state.history.append(record)

st.subheader("Report history")
if st.session_state.history:
    st.dataframe(
        st.session_state.history,
        hide_index=True,
        use_container_width=True,
    )
else:
    st.info("Create a report to begin your FitPulse history.")
