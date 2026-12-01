import pandas as pd
import matplotlib.pyplot as plt

# 1. Load dataset
df = pd.read_csv("employees.csv", encoding="cp1252")

# 2. Before cleaning summary
before = {
    "Rows": len(df),
    "Missing Values": df.isnull().sum().sum(),
    "Duplicates": df.duplicated().sum()
}

print("Missing values before cleaning:")
print(df.isnull().sum())

# 3. Fix data types
df["id"] = pd.to_numeric(df["id"], errors="coerce")
df["salary"] = pd.to_numeric(df["salary"], errors="coerce")
df["age"] = pd.to_numeric(df["age"], errors="coerce")
df["experience"] = pd.to_numeric(df["experience"], errors="coerce")

# 4. Standardise text
df["name"] = df["name"].str.strip().str.title()
df["department"] = df["department"].str.strip().str.upper()
df["city"] = df["city"].str.strip().str.title()

# 5. Remove duplicates
df = df.drop_duplicates().copy()

# 6. Handle missing values

# Salary - median reduces outlier influence
df["salary"] = df["salary"].fillna(df["salary"].median())
df["experience"] = df["experience"].fillna(df["experience"].median())

# Department and city - most common value
df["department"] = df["department"].fillna(
    df["department"].mode()[0]
)

df["city"] = df["city"].fillna(df["city"].mode()[0])

# Drop missing essential employee details
df = df.dropna(subset=["id", "name"])

# Convert data types
df["id"] = df["id"].astype(int)
df["department"] = df["department"].astype("category")
df["city"] = df["city"].astype("category")

# 7. Detect outliers using IQR
Q1 = df["salary"].quantile(0.25)
Q3 = df["salary"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

# Flag outliers instead of deleting records
df["salary_outlier"] = (
    (df["salary"] < lower) |
    (df["salary"] > upper)
)

print("\nDetected Outliers:")
print(df[df["salary_outlier"]])

# 8. After cleaning summary
after = {
    "Rows": len(df),
    "Missing Values": df.isnull().sum().sum(),
    "Duplicates": df.duplicated().sum()
}

# 9. Before and after comparison
summary = pd.DataFrame({
    "Before": before,
    "After": after
})

print("\nCleaning Summary:")
print(summary)

print("\nCleaned Data:")
print(df)

# 10. Save cleaned data
df.to_csv("clean_data.csv", index=False)

print("\nCleaned data saved successfully!")

# 11. Box plot
plt.boxplot(df["salary"])
plt.title("Employee Salary Outliers")
plt.ylabel("Salary")
plt.show()