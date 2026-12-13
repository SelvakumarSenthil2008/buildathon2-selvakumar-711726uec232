# 💗 FitPulse Wellness Dashboard

**One sentence:** A personalised Streamlit dashboard that turns height and weight into a BMI snapshot and practical wellness plan.

**Tool:** Streamlit

**Made by:** Selvakumar (711726UEC232)

**Event:** Buildathon 2

## Features

- Personal details and fitness goal selection
- Centimetres or feet-and-inches height input
- Kilograms or pounds weight input
- BMI status and healthy-weight range
- Suggested activity, hydration and meal guidance
- Personalised 7-day starting plan
- BMI comparison chart
- Session history with reset control

## Project structure

```text
project-streamlit/
├── app.py
├── requirements.txt
└── README.md
```

## Run locally

```powershell
cd C:\Users\selvam\Desktop\projects\buildathon2-selvakumar-711726uec232\project-streamlit
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open `http://localhost:8501`.

## What I learned

- Building and styling a web app with Streamlit
- Using Python calculations and conditional logic
- Keeping data in `st.session_state`
- Validating user input
- Organizing a small project for submission

## What I'd add next

- Save calculation history permanently
- Add age and gender-specific BMI ranges
- Add a BMI trend chart
