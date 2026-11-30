# pythonyoho
Local update - conflict test
GitHub update - conflict test

## Task 1: Terminal, VS Code, and Jupyter

- `project/notebooks/week1_practice.ipynb` compares a list comprehension with a loop using `%timeit` and includes four notebook-versus-script guidelines.
- `project/notebooks/week1_practice.py` is the notebook exported with `jupyter nbconvert --to script`.
- The debugger exercise uses `project/notebooks/debug_loop.py` with a breakpoint on the loop body.
- In PowerShell, `Select-String -Pattern "chennai" -CaseSensitive:$false employees.csv` is the equivalent of `grep -i "chennai" employees.csv`. It returns the four data rows whose city is Chennai: Arun, Priya, Divya, and Suresh.

## Task 2: Employee Data Analysis Kick-off

The analysis uses the workspace-provided `employees.csv`, copied to `project/data/employees.csv`. It contains 8 employee records and 5 columns (`id`, `name`, `department`, `salary`, and `city`). This small exercise dataset is suitable for practicing the analysis workflow; its results are illustrative, not representative workforce conclusions.

The first data check is in `project/notebooks/employee_analysis.ipynb`:

- Shape: 8 rows x 5 columns.
- All five columns have 8 non-null values.
- `describe()` reports an average salary of 58,500 and a median of 56,000; salaries range from 30,000 to 90,000.
- Missing values: 0 in every column.
- Duplicate rows: 0.

### Business questions

1. Which department has the highest average and median salary?
2. Which department has the largest number of employees?
3. Which city has the most employees?
4. How does salary vary across departments and cities?
5. What are the highest and lowest salaries, and which departments do those employees belong to?

### Reproduce

From the repository root, run:

```powershell
.\.venv\Scripts\python.exe -m jupyter nbconvert --to notebook --execute --inplace .\project\notebooks\employee_analysis.ipynb
.\.venv\Scripts\python.exe -m jupyter nbconvert --to script .\project\notebooks\week1_practice.ipynb
```

The analysis branch is `feature/data-analysis`. Repository: https://github.com/vishwavyoho/ai-training-week1
