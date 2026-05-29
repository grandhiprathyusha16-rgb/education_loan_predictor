import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))

st.title("Education Loan Eligibility Predictor")

# User Inputs
course_type = st.selectbox(
    "Course Type",
    [
        "Engineering",
        "MBA",
        "Medicine",
        "Degree",
        "MTech",
        "BPharmacy",
        "Law"
    ]
)

applicant_income = st.number_input(
    "Applicant Income"
)

coapplicant_income = st.number_input(
    "Coapplicant Income"
)

loan_amount = st.number_input(
    "Loan Amount"
)

credit_history = st.selectbox(
    "Credit History",
    [0, 1]
)

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=10.0
)

previous_percentage = st.number_input(
    "Previous Year Percentage",
    min_value=0.0,
    max_value=100.0
)

# Convert course type to number
course_mapping = {
    "Engineering": 0,
    "MBA": 1,
    "Medicine": 2,
    "Degree": 3,
    "MTech": 4,
    "BPharmacy": 5,
    "Law": 6
}

course_value = course_mapping[course_type]

# Prediction
if st.button("Predict"):

    data = np.array([
        course_value,
        applicant_income,
        coapplicant_income,
        loan_amount,
        credit_history,
        cgpa,
        previous_percentage
    ]).reshape(1, -1)

    prediction = model.predict(data)

    if prediction[0] == 1:
        st.success(
            "Eligible for Education Loan"
        )
    else:
        st.error(
            "Not Eligible for Education Loan"
        )