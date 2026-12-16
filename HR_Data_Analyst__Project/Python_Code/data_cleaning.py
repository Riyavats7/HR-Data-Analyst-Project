# 1. Import Libraries
import pandas as pd
# 2. Load Dataset
df = pd.read_csv("Dataset/hr_dataset.csv")


# ==========================================
# 3. Initial Data Inspection
# ==========================================

print("\nFirst Five Records:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)


# ==========================================
# 4. Missing Values Analysis
# ==========================================

print("\nMissing Values:")
print(df.isnull().sum())


# ==========================================
# 5. Duplicate Records Analysis
# ==========================================

print("\nDuplicate Records:")
print(df.duplicated().sum())


# ==========================================
# 6. Dataset Information
# ==========================================

print("\nDataset Information:")
df.info()


# ==========================================
# 7. Data Types Check
# ==========================================

print("\nData Types:")
print(df.dtypes)


# ==========================================
# 8. Date Format Conversion
# ==========================================

df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])


# ==========================================
# 9. Invalid Values Analysis
# ==========================================

invalid_age = df[
    (df["Age"] < 18) | (df["Age"] > 60)
]

invalid_salary = df[
    (df["Salary"] < 15000) | (df["Salary"] > 150000)
]

invalid_experience = df[
    (df["Experience"] < 0) | (df["Experience"] > 35)
]

print("\nInvalid Age Records:", len(invalid_age))
print("Invalid Salary Records:", len(invalid_salary))
print("Invalid Experience Records:", len(invalid_experience))


# ==========================================
# 10. Data Cleaning
# ==========================================

# Remove duplicate records
df = df.drop_duplicates()

# Remove records with invalid values
df = df[
    df["Age"].between(18, 60) &
    df["Salary"].between(15000, 150000) &
    df["Experience"].between(0, 35)
]

# Handle missing numeric values
numeric_columns = ["Age", "Salary", "Experience"]

for column in numeric_columns:
    df[column] = df[column].fillna(df[column].median())

# Handle missing categorical values
categorical_columns = [
    "Department",
    "JobRole",
    "Education",
    "Gender"
]

for column in categorical_columns:
    df[column] = df[column].fillna(df[column].mode()[0])

# Remove extra spaces from text columns
for column in categorical_columns:
    df[column] = df[column].str.strip()


# ==========================================
# 11. Final Data Validation
# ==========================================

print("\nMissing Values After Cleaning:")
print(df.isnull().sum())

print("\nDuplicate Records After Cleaning:")
print(df.duplicated().sum())

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nFinal Dataset Information:")
df.info()


# ==========================================
# 12. Save Cleaned Dataset
# ==========================================

df.to_csv("Dataset/cleaned_hr_dataset.csv", index=False)

print("\nCleaned Dataset Saved Successfully!")
