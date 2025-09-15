import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("student_performance_model.pkl")

st.title("🎓 Student Performance Predictor")
st.write("Enter student scores and check if they will PASS or FAIL")

# Input fields
math = st.number_input("Math Score", min_value=0, max_value=100, value=50)
reading = st.number_input("Reading Score", min_value=0, max_value=100, value=50)
writing = st.number_input("Writing Score", min_value=0, max_value=100, value=50)

# Predict button
if st.button("Predict"):
    new_student = pd.DataFrame([[math, reading, writing]],
                               columns=['math score', 'reading score', 'writing score'])
    result = model.predict(new_student)

    if result[0] == 1:
        st.success(" Student will PASS")
    else:
        st.error("Student will FAIL")
