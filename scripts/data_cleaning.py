
import pandas as pd
from pathlib import Path

# Load original raw dataset
df = pd.read_csv("data/raw_hr_dataset.csv")

print("========== DATA CLEANING STARTED ==========")
print("Original dataset shape:", df.shape)

# 1. Remove exact duplicate records
df = df.drop_duplicates()
print("Duplicates removed.")

# 2. Clean text columns by removing extra spaces
text_columns = df.select_dtypes(include=["str"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# 3. Standardize Department names
df["Department"] = df["Department"].replace({
    "it": "IT",
    "hr": "HR"
})

# 4. Convert columns to numeric
numeric_columns = [
    "Age",
    "Salary",
    "Experience",
    "Performance_Rating",
    "Attendance"
]

for column in numeric_columns:
    df[column] = pd.to_numeric(df[column], errors="coerce")

# 5. Handle invalid values
df.loc[(df["Age"] < 18) | (df["Age"] > 60), "Age"] = pd.NA
df.loc[df["Salary"] < 0, "Salary"] = pd.NA
df.loc[(df["Attendance"] < 0) | (df["Attendance"] > 100),
       "Attendance"] = pd.NA

# 6. Convert Joining_Date to datetime
df["Joining_Date"] = pd.to_datetime(
    df["Joining_Date"], errors="coerce"
)

# 7. Fill missing numerical values with median
imputation_columns = [
    "Age",
    "Salary",
    "Experience",
    "Performance_Rating",
    "Attendance"
]

for column in imputation_columns:
    df[column] = df[column].fillna(df[column].median())

# 8. Handle missing Department
df["Department"] = df["Department"].fillna("Unknown")

# 9. Save cleaned dataset
csv_path = Path("data/cleaned_hr_dataset.csv")
excel_path = Path("data/cleaned_hr_dataset.xlsx")

df.to_csv(csv_path, index=False)
df.to_excel(excel_path, index=False)

# 10. Final validation
print("\n========== CLEANING SUMMARY ==========")
print("Final dataset shape:", df.shape)
print("Remaining duplicates:", df.duplicated().sum())

print("\nRemaining missing values:")
print(df.isnull().sum())

print("\nInvalid Age:",
      ((df["Age"] < 18) | (df["Age"] > 60)).sum())

print("Invalid Salary:", (df["Salary"] < 0).sum())

print("Invalid Attendance:",
      ((df["Attendance"] < 0) | (df["Attendance"] > 100)).sum())

print("\nCleaned CSV saved:", csv_path)
print("Cleaned Excel saved:", excel_path)

print("\n========== CLEANING COMPLETED ==========")
