import pandas as pd
import numpy as np
import random
from pathlib import Path

# Reproducibility
random.seed(42)
np.random.seed(42)

# Dataset configuration
num_records = 500

departments = ["HR", "IT", "Finance", "Sales", "Marketing", "Operations"]
roles = ["Analyst", "Manager", "Executive", "Developer", "Specialist"]
genders = ["Male", "Female", "Other"]
education = ["Bachelor's", "Master's", "Diploma", "PhD"]
statuses = ["Active", "Resigned", "On Leave"]

# Generate employee data
data = []

for i in range(1, num_records + 1):
    department = random.choice(departments)

    data.append({
        "Employee_ID": f"EMP{i:04d}",
        "Name": f"Employee_{i}",
        "Age": random.randint(21, 60),
        "Gender": random.choice(genders),
        "Department": department,
        "Job_Role": random.choice(roles),
        "Salary": random.randint(18000, 120000),
        "Joining_Date": pd.Timestamp(
            random.randint(2018, 2026),
            random.randint(1, 12),
            random.randint(1, 28)
        ),
        "Experience": round(random.uniform(0, 20), 1),
        "Performance_Rating": random.randint(1, 5),
        "Attendance": random.randint(60, 100),
        "Education": random.choice(education),
        "Employment_Status": random.choice(statuses)
    })

df = pd.DataFrame(data)

# Introduce intentional data quality issues

# Missing values
for column in ["Age", "Salary", "Department", "Performance_Rating"]:
    indices = np.random.choice(df.index, 10, replace=False)
    df.loc[indices, column] = np.nan

# Duplicate records
df = pd.concat([df, df.iloc[:5]], ignore_index=True)

# Inconsistent department labels
df.loc[10:15, "Department"] = "it"
df.loc[20:25, "Department"] = "HR "

# Invalid values
df.loc[30, "Age"] = 150
df.loc[31, "Salary"] = -5000
df.loc[32, "Attendance"] = 120

# Save raw dataset
output_path = Path("data/raw_hr_dataset.csv")
df.to_csv(output_path, index=False)

print("Raw HR dataset generated successfully!")
print("Dataset shape:", df.shape)
print("\nFirst 5 records:")
print(df.head())
print("\nMissing values:")
print(df.isnull().sum())