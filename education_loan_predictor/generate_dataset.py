import pandas as pd
import random

course_types = [
    "Engineering",
    "MBA",
    "Medicine",
    "Degree",
    "MTech",
    "BPharmacy",
    "Law"
]

data = []

for i in range(500):

    course = random.choice(course_types)

    applicant_income = random.randint(10000, 100000)

    coapplicant_income = random.randint(20000, 150000)

    loan_amount = random.randint(100000, 1500000)

    credit_history = random.choice([0, 1])

    cgpa = round(random.uniform(5.5, 9.8), 1)

    previous_percentage = random.randint(55, 95)

    # Loan eligibility logic
    if (
        cgpa >= 7.0
        and previous_percentage >= 70
        and credit_history == 1
        and (applicant_income + coapplicant_income) >= 50000
    ):
        loan_status = "Y"
    else:
        loan_status = "N"

    data.append([
        course,
        applicant_income,
        coapplicant_income,
        loan_amount,
        credit_history,
        cgpa,
        previous_percentage,
        loan_status
    ])

columns = [
    "Course_Type",
    "ApplicantIncome",
    "CoapplicantIncome",
    "LoanAmount",
    "Credit_History",
    "CGPA",
    "Previous_Year_Percentage",
    "Loan_Status"
]

df = pd.DataFrame(data, columns=columns)

df.to_csv("dataset.csv", index=False)

print("Dataset created successfully!")