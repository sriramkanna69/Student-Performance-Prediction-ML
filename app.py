import streamlit as st
import pickle

# Load Model
model = pickle.load(
    open("student_score_model.pkl", "rb")
)

st.title("Student Performance Predictor")

study_hours = st.number_input(
    "Weekly Self Study Hours",
    min_value=0.0,
    max_value=50.0
)

attendance = st.number_input(
    "Attendance Percentage",
    min_value=0.0,
    max_value=100.0
)

participation = st.number_input(
    "Class Participation",
    min_value=0.0,
    max_value=10.0
)

if st.button("Predict"):

    prediction = model.predict(
        [[
            study_hours,
            attendance,
            participation
        ]]
    )

    st.success(
        f"Predicted Score: {prediction[0]:.2f}"
    )