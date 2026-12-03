
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/cleaned_hr_dataset.csv")

print("========== FINAL DATA VALIDATION ==========")

# 1. Dataset dimensions
print("\n1. Dataset Shape:")
print(df.shape)

# 2. Check duplicate records
print("\n2. Duplicate Records:")
print(df.duplicated().sum())

# 3. Check missing values
print("\n3. Missing Values:")
print(df.isnull().sum().sum())

# 4. Check invalid values
print("\n4. Invalid Data Checks:")

print("Age outside 18-60:",
      ((df["Age"] < 18) | (df["Age"] > 60)).sum())

print("Negative Salary:",
      (df["Salary"] < 0).sum())

print("Attendance outside 0-100:",
      ((df["Attendance"] < 0) | (df["Attendance"] > 100)).sum())

print("Performance Rating outside 1-5:",
      ((df["Performance_Rating"] < 1) |
       (df["Performance_Rating"] > 5)).sum())

# 5. Check department standardization
print("\n5. Department Categories:")
print(df["Department"].value_counts())

# 6. Check date format
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"], errors="coerce"
)

print("\n6. Invalid Joining Dates:")
print(df["Joining_Date"].isnull().sum())

# 7. Statistical summary
print("\n7. Numerical Summary:")
print(df[[
    "Age",
    "Salary",
    "Experience",
    "Performance_Rating",
    "Attendance"
]].describe())

print("\n========== VALIDATION COMPLETED ==========")