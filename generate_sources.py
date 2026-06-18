import pandas as pd
import numpy as np
import random
import os
import json

print("Generating disparate data sources for ETL pipeline...")

np.random.seed(42)
random.seed(42)

# Source 1: Employees (CSV)
employees = []
for i in range(1, 501):
    employees.append({
        'emp_id': f'E{1000 + i}',
        'first_name': random.choice(['John', 'Jane', 'Alice', 'Bob', 'Charlie']),
        'last_name': random.choice(['Smith', 'Doe', 'Johnson', 'Brown', 'Davis']),
        'department_code': random.choice(['D01', 'D02', 'D03', 'D04']),
        'salary': random.randint(40000, 120000)
    })
df_emp = pd.DataFrame(employees)
# Introduce some bad data
df_emp.loc[10, 'salary'] = 'forty thousand'
df_emp.to_csv('source1_employees.csv', index=False)

# Source 2: Departments (JSON)
departments = [
    {'dept_code': 'D01', 'dept_name': 'Engineering', 'location': 'Building A'},
    {'dept_code': 'D02', 'dept_name': 'Sales', 'location': 'Building B'},
    {'dept_code': 'D03', 'dept_name': 'Marketing', 'location': 'Building C'},
    {'dept_code': 'D04', 'dept_name': 'HR', 'location': 'Building A'}
]
with open('source2_departments.json', 'w') as f:
    json.dump(departments, f)

# Source 3: Performance Reviews (Mock API response - JSON)
reviews = []
for i in range(1, 450): # Not all employees have reviews
    reviews.append({
        'employeeId': f'E{1000 + random.randint(1, 500)}',
        'rating': random.choice([1, 2, 3, 4, 5]),
        'review_date': f"2023-{random.randint(1,12):02d}-15"
    })
with open('source3_reviews_api.json', 'w') as f:
    json.dump(reviews, f)

print("Source data generated successfully.")
