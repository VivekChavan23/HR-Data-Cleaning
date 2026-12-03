import pandas as pd

# Load raw HR dataset
df = pd.read_csv("data/raw_hr_dataset.csv")

print("========== DATASET OVERVIEW ==========")

print("\n1. Dataset Shape:")
print(df.shape)

print("\n2. Column Names:")
print(df.columns.tolist())

print("\n3. Data Types:")
print(df.dtypes)

print("\n4. Dataset Information:")
df.info()

print("\n5. Statistical Summary:")
print(df.describe(include="all"))

print("\n6. Duplicate Records:")
print(df.duplicated().sum())

print("\n7. Missing Values:")
print(df.isnull().sum())

print("\n8. Unique Department Values:")
print(df["Department"].unique())

print("\n9. Invalid Values Check:")
print("Age below 18 or above 60:", 
      ((df["Age"] < 18) | (df["Age"] > 60)).sum())

print("Negative Salary:", (df["Salary"] < 0).sum())

print("Attendance above 100:", (df["Attendance"] > 100).sum())