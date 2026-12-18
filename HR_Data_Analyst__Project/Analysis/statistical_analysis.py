import pandas as pd
import matplotlib.pyplot as plt
#Load the cleaned HR dataset
df = pd.read_csv("Dataset/cleaned_hr_dataset.csv")

# Convert JoiningDate into datetime format
df["JoiningDate"] = pd.to_datetime(df["JoiningDate"])

# Generate descriptive statistics
print(df.describe())

# Show employee count and average salary department wise
department_analysis = df.groupby("Department").agg(
    Employee_Count=("EmployeeID", "count"),
    Average_Salary=("Salary", "mean")
)

print("\nDepartment-wise Analysis:")
print(department_analysis)

#Overall Salary Analysis
print("\nOverall Salary Analysis:")
print("Average Salary:", df["Salary"].mean())
print("Highest Salary:", df["Salary"].max())
print("Lowest Salary:", df["Salary"].min())

#Experience Analysis
print("\nExperience Analysis:")
print("Average Experience:", df["Experience"].mean())
print("Highest Experience:", df["Experience"].max())
print("Lowest Experience:", df["Experience"].min())

#Age Analysis
print("\nAge Analysis:")
print("Average Age:", df["Age"].mean())
print("Highest Age:", df["Age"].max())
print("Lowest Age:", df["Age"].min())

#Gender-wise Employee Analysis
print("\nGender-wise Employee Count:")
print(df["Gender"].value_counts())

#Job Role-wise Employee Analysis
print("\nJob Role-wise Employee Count:")
print(df["JobRole"].value_counts())

#Joining Year Analysis
print("\nYear-wise Employee Joining Count:")
print(df["JoiningDate"].dt.year.value_counts().sort_index())

#Department-wise Employee Count Chart
plt.figure(figsize=(10, 6))
plt.bar(
    department_analysis.index,
    department_analysis["Employee_Count"]
)
plt.title("Department-wise Employee Count")
plt.xlabel("Department")
plt.ylabel("Number of Employees")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("Analysis/department_employee_count.png")
plt.show()

#Department-wise Average Salary Chart
plt.figure(figsize=(10, 6))
plt.bar(
    department_analysis.index,
    department_analysis["Average_Salary"]
)
plt.title("Department-wise Average Salary")
plt.xlabel("Department")
plt.ylabel("Average Salary")

plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("Analysis/department_average_salary.png")
plt.show()

#Overall Salary Distribution Chart
plt.figure(figsize=(10, 6))
plt.hist(df["Salary"], bins=10, edgecolor="black")

plt.title("Overall Salary Distribution")
plt.xlabel("Salary")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("Analysis/overall_salary_distribution.png")
plt.show()

#Gender-wise Employee Distribution Chart
gender_count = df["Gender"].value_counts()
plt.figure(figsize=(7, 7))
plt.pie(
    gender_count,
    labels=gender_count.index,
    autopct="%1.1f%%"
)
plt.title("Gender-wise Employee Distribution")
plt.savefig("Analysis/gender_employee_distribution.png")
plt.show()

#Joining Year-wise Employee Count Chart
year_count = df["JoiningDate"].dt.year.value_counts().sort_index()
plt.figure(figsize=(10, 6))
plt.bar(year_count.index, year_count.values)
plt.xticks(year_count.index)

plt.title("Year-wise Employee Joining Count")
plt.xlabel("Joining Year")
plt.ylabel("Number of Employees")

plt.tight_layout()
plt.savefig("Analysis/yearly_employee_joining.png")
plt.show()

#Key Findings and Observations

print("\nKey Findings and Observations:")

print("\nDepartment with Most Employees:")
print(department_analysis["Employee_Count"].idxmax())

print("\nDepartment with Highest Average Salary:")
print(department_analysis["Average_Salary"].idxmax())

print("\nOverall Average Salary:")
print(df["Salary"].mean())

print("\nGender Category with Most Employees:")
print(gender_count.idxmax())

print("\nYear with Most Employee Joinings:")
print(year_count.idxmax())
