"""
Generates a synthetic HR employee dataset for the attrition analysis
portfolio project. Loosely inspired by the structure of the well-known
IBM HR Analytics dataset, but entirely fabricated - no real employees,
no real company.
"""
import random
from faker import Faker
import pandas as pd
import numpy as np

fake = Faker()
Faker.seed(7)
random.seed(7)
np.random.seed(7)

N = 1470

DEPARTMENTS = {
    "Sales": ["Sales Executive", "Sales Representative", "Sales Manager"],
    "R&D": ["Research Scientist", "Laboratory Technician", "Manufacturing Director"],
    "HR": ["HR Specialist", "HR Manager"],
    "Finance": ["Financial Analyst", "Accountant", "Finance Manager"],
    "IT": ["Software Engineer", "Data Analyst", "IT Support"],
}

EDUCATION_FIELDS = ["Life Sciences", "Medical", "Marketing", "Technical Degree", "Business", "Human Resources"]
MARITAL = ["Single", "Married", "Divorced"]

rows = []
for emp_id in range(1, N + 1):
    dept = random.choices(list(DEPARTMENTS.keys()), weights=[0.35, 0.30, 0.08, 0.12, 0.15])[0]
    role = random.choice(DEPARTMENTS[dept])
    age = int(np.clip(np.random.normal(37, 9), 18, 60))
    tenure = int(np.clip(np.random.exponential(5), 0, min(age - 18, 37)))
    years_in_role = min(tenure, int(np.clip(np.random.exponential(2.5), 0, tenure if tenure > 0 else 1)))
    monthly_income = int(np.clip(np.random.normal(6500, 4000), 1500, 20000))
    job_satisfaction = random.randint(1, 4)
    env_satisfaction = random.randint(1, 4)
    work_life_balance = random.randint(1, 4)
    overtime = random.random() < 0.30
    business_travel = random.choices(
        ["Non-Travel", "Travel_Rarely", "Travel_Frequently"], weights=[0.2, 0.6, 0.2]
    )[0]
    distance_from_home = random.randint(1, 30)
    performance_rating = random.choices([3, 4], weights=[0.85, 0.15])[0]
    num_companies_worked = random.randint(0, 8)
    training_times = random.randint(0, 6)
    marital_status = random.choices(MARITAL, weights=[0.32, 0.46, 0.22])[0]
    percent_salary_hike = random.randint(11, 25)
    stock_option_level = random.choices([0, 1, 2, 3], weights=[0.4, 0.35, 0.18, 0.07])[0]

    # ---- Attrition probability model ----
    # Built so downstream EDA finds real, sensible signal (not noise):
    # overtime, low satisfaction, low pay, frequent travel, and short
    # tenure all push attrition risk up - mirroring well-documented
    # real-world HR attrition drivers.
    risk = 0.03
    if overtime:
        risk += 0.09
    if job_satisfaction <= 2:
        risk += 0.06
    if env_satisfaction <= 2:
        risk += 0.04
    if work_life_balance <= 2:
        risk += 0.05
    if monthly_income < 3500:
        risk += 0.06
    if business_travel == "Travel_Frequently":
        risk += 0.05
    if tenure <= 1:
        risk += 0.07
    if age < 25:
        risk += 0.04
    if stock_option_level == 0:
        risk += 0.02
    risk = min(risk, 0.75)

    attrition = "Yes" if random.random() < risk else "No"

    rows.append({
        "employee_id": emp_id,
        "age": age,
        "department": dept,
        "job_role": role,
        "education_field": random.choice(EDUCATION_FIELDS),
        "marital_status": marital_status,
        "years_at_company": tenure,
        "years_in_current_role": years_in_role,
        "monthly_income": monthly_income,
        "percent_salary_hike": percent_salary_hike,
        "job_satisfaction": job_satisfaction,
        "environment_satisfaction": env_satisfaction,
        "work_life_balance": work_life_balance,
        "performance_rating": performance_rating,
        "overtime": "Yes" if overtime else "No",
        "business_travel": business_travel,
        "distance_from_home": distance_from_home,
        "num_companies_worked": num_companies_worked,
        "training_times_last_year": training_times,
        "stock_option_level": stock_option_level,
        "gender": random.choice(["Male", "Female"]),
        "attrition": attrition,
    })

df = pd.DataFrame(rows)
df.to_csv("data/hr_data.csv", index=False)
print(f"Generated {len(df)} employee records.")
print(f"Attrition rate: {(df.attrition == 'Yes').mean():.1%}")
