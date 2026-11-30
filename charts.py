import pandas as pd
import matplotlib.pyplot as plt

# Load data
df = pd.read_csv('employees.csv')

# 1. Bar Chart - Average Salary per Department
avg_salary = df.groupby('department')['salary'].mean()
plt.figure()
avg_salary.plot(kind='bar', color=['skyblue', 'orange', 'green', 'pink'])
plt.title('Average Salary per Department')
plt.xlabel('Department')
plt.ylabel('Average Salary')
plt.tight_layout()
plt.savefig('bar_avg_salary.png')
plt.show()

# 2. Histogram - Salary Distribution (5 bins)
plt.figure()
plt.hist(df['salary'], bins=5, color='purple', edgecolor='black')
plt.title('Salary Distribution')
plt.xlabel('Salary')
plt.ylabel('Number of Employees')
plt.tight_layout()
plt.savefig('hist_salary.png')
plt.show()

# 3. Scatter Plot - ID vs Salary, colour by Department
plt.figure()
for dept, group in df.groupby('department'):
    plt.scatter(group['id'], group['salary'], label=dept)
plt.title('ID vs Salary by Department')
plt.xlabel('ID')
plt.ylabel('Salary')
plt.legend()
plt.tight_layout()
plt.savefig('scatter_id_salary.png')
plt.show()

# 4. Line Chart - Monthly Sales
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
sales = [12, 15, 14, 18, 22, 25]
plt.figure()
plt.plot(months, sales, marker='o', color='red')
plt.title('Monthly Sales (Jan - Jun)')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.grid(True)
plt.tight_layout()
plt.savefig('line_monthly_sales.png')
plt.show()

print("All 4 charts saved as PNG!")