
# HR Data Cleaning and Preparation Project

## Project Overview
This project focuses on collecting, cleaning, preparing, and validating HR employee data using Python and Pandas.

A simulated HR dataset containing 500 employee records was created with intentional data quality issues to demonstrate practical data cleaning techniques.

## Objectives
- Identify missing values and duplicate records.
- Detect invalid and inconsistent data.
- Standardize categorical values.
- Handle missing and invalid numerical values.
- Convert date columns into the correct format.
- Validate the cleaned dataset.

## Tools and Technologies
- Python 3.13.1
- Pandas
- NumPy
- Jupyter Notebook
- Excel

## Dataset Details
The dataset contains 13 columns:

Employee_ID, Name, Age, Gender, Department, Job_Role, Salary, Joining_Date, Experience, Performance_Rating, Attendance, Education, Employment_Status.

The original dataset contains 505 rows, including 5 intentionally added duplicate records.

## Data Cleaning Process
1. Removed duplicate records.
2. Removed extra spaces from text columns.
3. Standardized department names.
4. Converted numerical columns into numeric data types.
5. Identified and handled invalid Age, Salary, and Attendance values.
6. Converted Joining_Date into datetime format.
7. Filled missing numerical values using median imputation.
8. Replaced missing department values with "Unknown".
9. Exported the cleaned dataset into CSV and Excel formats.

## Validation Results

| Metric | Final Result |
|---|---:|
| Final Records | 500 |
| Columns | 13 |
| Duplicate Records | 0 |
| Missing Values | 0 |
| Invalid Age Values | 0 |
| Invalid Salary Values | 0 |
| Invalid Attendance Values | 0 |
| Invalid Performance Ratings | 0 |
| Invalid Joining Dates | 0 |

## Project Structure

HR_Data_Cleaning/
- analysis/
- data/
  - raw_hr_dataset.csv
  - cleaned_hr_dataset.csv
  - cleaned_hr_dataset.xlsx
- reports/
- scripts/
  - generate_dataset.py
  - inspect_dataset.py
  - data_cleaning.py
  - validate_dataset.py
- README.md

## How to Run

1. Activate the Python virtual environment.
2. Install the required libraries.
3. Generate the raw dataset:

   python scripts/generate_dataset.py

4. Inspect the dataset:

   python scripts/inspect_dataset.py

5. Clean the dataset:

   python scripts/data_cleaning.py

6. Validate the cleaned dataset:

   python scripts/validate_dataset.py

## Conclusion

The project successfully transformed a simulated HR dataset containing data quality issues into a cleaned and validated dataset with 500 employee records and 13 columns.

The final dataset contains no missing values, duplicate records, or identified invalid values within the validation checks performed.

## Note
This project uses simulated employee data for educational and demonstration purposes. It does not contain real employee information.
