import streamlit as st

st.title("📊 Student Marks & Grade Calculator")

name = st.text_input("Student Name", "Selva")

# Layout: 3 subjects side by side using columns
col1, col2, col3 = st.columns(3)
with col1:
    tamil = st.number_input("Tamil", min_value=0, max_value=100, value=85)
with col2:
    english = st.number_input("English", min_value=0, max_value=100, value=78)
with col3:
    maths = st.number_input("Maths", min_value=0, max_value=100, value=92)

total = tamil + english + maths
average = total / 3

# TODO 1: Add Science and Social marks (2 more columns or sliders) and update total & average

# Show summary metrics
m1, m2 = st.columns(2)
m1.metric("Total Marks", f"{total} / 300")
m2.metric("Average", f"{average:.1f}%")

st.progress(int(average))

# Grade calculation
if average >= 90:
    grade = "A+"
elif average >= 75:
    grade = "A"
elif average >= 60:
    grade = "B"
elif average >= 40:
    grade = "C"
else:
    grade = "Fail"

# TODO 2: Show Pass/Fail per subject (pass mark = 40)

if grade == "Fail":
    st.error(f"{name}'s Grade: {grade}")
else:
    st.success(f"{name}'s Grade: {grade}")
