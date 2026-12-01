import pandas as pd
import numpy as np

# 1. Load cleaned dataset
df = pd.read_csv("clean_data.csv")

print("Employee Dataset:")
print(df)

# Exclude flagged outliers for salary analysis
analysis = df[df["salary_outlier"] == False].copy()

# 2. Summary statistics
print("\nSummary Statistics:")

print(analysis[["salary"]].agg(
    ["mean", "median", "min", "max", "std"]
))

# 3. Department-wise analysis
print("\nDepartment-wise Analysis:")

print(analysis.groupby("department").agg(
    average_salary=("salary", "mean"),
    total_salary=("salary", "sum"),
    employee_count=("id", "count")
))

# 4. City-wise analysis
print("\nCity-wise Analysis:")

print(analysis.groupby("city").agg(
    average_salary=("salary", "mean"),
    employee_count=("id", "count")
))

# 5. Correlation
# ID is excluded because it is only an identifier
numeric = analysis[["salary"]]

print("\nCorrelation Matrix:")
print(numeric.corr())

print("\nTop 3 Relationships:")

if numeric.shape[1] < 2:
    print("Not enough meaningful numeric columns")
else:
    corr = numeric.corr()

    upper = corr.where(
        np.triu(np.ones(corr.shape), k=1).astype(bool)
    )

    pairs = upper.stack()

    print(pairs.loc[
        pairs.abs().sort_values(ascending=False).index
    ].head(3))

# 6. Business Questions

# Q1: Total number of employees
print("\nQ1. Total Employees:")
print(len(df))

# Q2: Average employee salary
print("\nQ2. Average Salary:")
print(round(analysis["salary"].mean(), 2))

# Q3: Department with highest average salary
print("\nQ3. Highest Paying Department:")

dept_salary = analysis.groupby("department")["salary"].mean()

print(dept_salary.idxmax())
print(round(dept_salary.max(), 2))

# Q4: City with most employees
print("\nQ4. City with Most Employees:")

city_count = df["city"].value_counts()

print(city_count.idxmax())
print(city_count.max())

# Q5: Number of employees in each department
print("\nQ5. Employees in Each Department:")
print(df["department"].value_counts())

# 7. Create second table
budget = pd.DataFrame({
    "department": ["IT", "HR", "SALES", "FINANCE"],
    "budget": [500000, 200000, 300000, 400000]
})

print("\nDepartment Budget Table:")
print(budget)

# 8. Merge employee and budget tables
merged = pd.merge(
    df,
    budget,
    on="department",
    how="left"
)

print("\nMerged Dataset:")
print(merged)

# 9. Bonus Challenge - Pivot Table
pivot = pd.pivot_table(
    analysis,
    values="salary",
    index="department",
    columns="city",
    aggfunc="mean",
    fill_value=0
)

print("\nPivot Table:")
print(pivot)

print("\nTask 2 Analysis Completed!")