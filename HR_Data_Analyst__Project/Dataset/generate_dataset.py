import pandas as pd
import random
from datetime import datetime, timedelta


# Dataset settings
total_employees = 1000
starting_employee_id = 1001


# Employee options
departments = [
    "HR", "IT", "Finance", "Sales", "Marketing",
    "Operations", "Engineering", "Customer Support",
    "Administration", "Research", "Legal", "Training"
]

job_roles = [
    "HR Executive",
    "Software Developer",
    "Accountant",
    "Sales Executive",
    "Data Analyst",
    "Marketing Manager",
    "Project Manager",
    "Business Analyst",
    "Customer Support Executive",
    "Operations Manager",
    "Research Analyst",
    "Training Specialist"
]

education_levels = [
    "High School",
    "Diploma",
    "Bachelor's",
    "Master's",
    "PhD"
]

genders = ["Male", "Female", "Other"]


# Employee value ranges
min_age = 21
max_age = 60

min_salary = 15000
max_salary = 150000

min_experience = 0
max_experience = 35

performance_ratings = [1, 2, 3, 4, 5]


# Joining date settings
start_date = datetime(2015, 1, 1)
end_date = datetime(2026, 12, 1)


# Generate employee records
employees = []

for i in range(total_employees):
    employee_id = starting_employee_id + i

    age = random.randint(min_age, max_age)
    salary = random.randint(min_salary, max_salary)
    experience = random.randint(min_experience, max_experience)

    department = random.choice(departments)
    job_role = random.choice(job_roles)
    education = random.choice(education_levels)
    gender = random.choice(genders)
    performance = random.choice(performance_ratings)

    date_difference = (end_date - start_date).days
    joining_date = start_date + timedelta(days=random.randint(0, date_difference))

    employee = {
        "EmployeeID": employee_id,
        "Age": age,
        "Salary": salary,
        "Experience": experience,
        "Department": department,
        "JobRole": job_role,
        "Education": education,
        "Gender": gender,
        "PerformanceRating": performance,
        "JoiningDate": joining_date
    }
    employees.append(employee)
    
# Create and save the dataset
df = pd.DataFrame(employees)
df.to_csv("Dataset/hr_dataset.csv", index=False)


# Check the generated dataset
print(df.head())
print("Total employee records:", len(df))
print("Dataset shape:", df.shape)