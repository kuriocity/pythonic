"""
Pandas — Data Manipulation
--------------------------
The DataFrame — Python's answer to Excel/SQL/SQL on steroids.
Run: source .venv/bin/activate && python 13_pandas.py
"""

import pandas as pd
import numpy as np

# ============================================================
# 1. SERIES & DATAFRAME — the two core data structures
# ============================================================
print("Series & DataFrame:")

# Series = labeled 1D array (like a column)
s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
print(f"  Series:\n{s}")

# DataFrame = labeled 2D table (like a spreadsheet/SQL table)
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie", "Diana"],
    "age": [25, 30, 35, 28],
    "city": ["NYC", "LA", "NYC", "SF"],
    "salary": [70000, 85000, 90000, 75000]
})
print(f"\nDataFrame:\n{df}")

# ============================================================
# 2. READING DATA — from CSV, JSON, Excel, SQL, etc.
# ============================================================
# df = pd.read_csv("data.csv")
# df = pd.read_json("data.json")
# df = pd.read_excel("data.xlsx")
# df = pd.read_sql("SELECT * FROM users", connection)
# df = pd.read_parquet("data.parquet")  # Fast columnar format

# For demo, let's save and reload
df.to_csv("demo_data.csv", index=False)
df = pd.read_csv("demo_data.csv")
print(f"\nLoaded from CSV:\n{df}")

# ============================================================
# 3. INSPECTION — first things to do with any dataset
# ============================================================
print("\nInspection:")
print(f"  Shape: {df.shape}")         # (rows, cols)
print(f"  Columns: {list(df.columns)}")
print(f"  dtypes:\n{df.dtypes}")
print(f"  Head:\n{df.head(2)}")
print(f"  Describe:\n{df.describe()}")
print(f"  Info:")
df.info()

# ============================================================
# 4. SELECTION — loc (label), iloc (position), []
# ============================================================
print("\nSelection:")

# Column selection
print(f"  Single col:\n{df['name']}")
print(f"  Multiple cols:\n{df[['name', 'salary']]}")

# loc — label-based
print(f"\n  loc[0]:\n{df.loc[0]}")                    # Row by label
print(f"  loc[0:2, 'name':'age']:\n{df.loc[0:2, 'name':'age']}")  # Slicing

# iloc — integer position-based
print(f"\n  iloc[0]:\n{df.iloc[0]}")
print(f"  iloc[0:2, 0:2]:\n{df.iloc[0:2, 0:2]}")

# Boolean selection (WHERE clause in SQL)
print(f"\n  NYC employees:\n{df[df['city'] == 'NYC']}")
print(f"  High salary:\n{df[df['salary'] > 80000]}")

# ============================================================
# 5. FILTERING & QUERYING
# ============================================================
print("\nFiltering & querying:")

# Multiple conditions (use & for AND, | for OR, ~ for NOT)
nyc_high = df[(df['city'] == 'NYC') & (df['salary'] > 80000)]
print(f"  NYC with salary > 80k:\n{nyc_high}")

# query method (more readable for complex filters)
result = df.query("city == 'NYC' and salary > 80000")
print(f"\n  Using query():\n{result}")

# isin
result = df[df['city'].isin(['NYC', 'SF'])]
print(f"\n  isin(['NYC', 'SF']):\n{result}")

# ============================================================
# 6. SORTING
# ============================================================
print("\nSorting:")
print(f"  By salary (desc):\n{df.sort_values('salary', ascending=False)}")
print(f"  By name then salary:\n{df.sort_values(['name', 'salary'])}")

# ============================================================
# 7. CREATING NEW COLUMNS
# ============================================================
print("\nNew columns:")
df['bonus'] = df['salary'] * 0.1
df['senior'] = df['age'] >= 30
df['salary_level'] = df['salary'].apply(
    lambda x: 'high' if x > 85000 else 'medium' if x > 75000 else 'low'
)
print(df[['name', 'salary', 'bonus', 'senior', 'salary_level']])

# ============================================================
# 8. GROUPBY — SQL GROUP BY / Excel Pivot Tables
# ============================================================
print("\nGroupBy:")
grouped = df.groupby('city')
print(f"  Mean by city:\n{grouped[['age', 'salary']].mean()}")
print(f"  Count by city:\n{grouped.size()}")
print(f"  Salary range by city:\n{grouped['salary'].agg(['min', 'max', 'mean'])}")

# Multiple aggregations
print(f"\n  Agg dict:\n{df.groupby('city').agg({
    'salary': ['mean', 'max'],
    'age': 'mean'
})}")

# ============================================================
# 9. MISSING DATA — handle NaN/None
# ============================================================
print("\nMissing data:")
df_missing = pd.DataFrame({
    'A': [1, 2, np.nan, 4],
    'B': [np.nan, 2, 3, 4],
    'C': [1, np.nan, np.nan, 4]
})
print(f"  DataFrame:\n{df_missing}")
print(f"  isnull:\n{df_missing.isnull().sum()}")

# Fill
print(f"  fillna(0):\n{df_missing.fillna(0)}")
print(f"  fillna mean:\n{df_missing.fillna(df_missing.mean())}")

# Drop
print(f"  dropna:\n{df_missing.dropna()}")
print(f"  dropna(thresh=2):\n{df_missing.dropna(thresh=2)}")  # Keep rows with >= 2 non-null

# ============================================================
# 10. STRING OPERATIONS
# ============================================================
print("\nString operations:")
df['name_lower'] = df['name'].str.lower()
df['name_len'] = df['name'].str.len()
df['first_letter'] = df['name'].str[0]
print(df[['name', 'name_lower', 'name_len', 'first_letter']])

# ============================================================
# 11. MERGE & JOIN — SQL-like joins
# ============================================================
print("\nMerge & join:")
employees = pd.DataFrame({
    'emp_id': [1, 2, 3],
    'name': ['Alice', 'Bob', 'Charlie'],
    'dept_id': [101, 102, 101]
})

departments = pd.DataFrame({
    'dept_id': [101, 102, 103],
    'dept_name': ['Engineering', 'Marketing', 'Sales']
})

# Inner join (default)
merged = pd.merge(employees, departments, on='dept_id')
print(f"  Inner join:\n{merged}")

# Left join
merged = pd.merge(employees, departments, on='dept_id', how='left')
print(f"\n  Left join:\n{merged}")

# ============================================================
# 12. PIVOT TABLES
# ============================================================
print("\nPivot tables:")
sales = pd.DataFrame({
    'date': ['2024-01', '2024-01', '2024-02', '2024-02'],
    'product': ['A', 'B', 'A', 'B'],
    'revenue': [100, 200, 150, 250]
})

pivot = sales.pivot_table(
    values='revenue',
    index='date',
    columns='product',
    aggfunc='sum'
)
print(f"  Pivot:\n{pivot}")

# ============================================================
# 13. APPLY & MAP — row/column transformations
# ============================================================
print("\nApply & map:")

# apply — works on rows or columns
df['salary_k'] = df['salary'].apply(lambda x: f"${x/1000:.0f}k")
print(df[['name', 'salary_k']])

# apply on axis=1 (row-wise)
df['summary'] = df.apply(
    lambda row: f"{row['name']} ({row['age']}) - ${row['salary']/1000:.0f}k",
    axis=1
)
print(df[['name', 'summary']])

# map — element-wise transformation
city_map = {'NYC': 'New York', 'LA': 'Los Angeles', 'SF': 'San Francisco'}
df['city_full'] = df['city'].map(city_map)
print(df[['city', 'city_full']])

# ============================================================
# 14. WINDOW FUNCTIONS — rolling, expanding
# ============================================================
print("\nWindow functions:")
ts = pd.DataFrame({
    'date': pd.date_range('2024-01-01', periods=10),
    'value': [10, 12, 11, 14, 13, 15, 16, 14, 17, 18]
})

ts['rolling_3'] = ts['value'].rolling(3).mean()  # 3-day moving average
ts['expanding'] = ts['value'].expanding().mean()  # Cumulative mean
ts['pct_change'] = ts['value'].pct_change()       # % change from previous

print(ts)

# ============================================================
# 15. CHAINING — method chaining (like jQuery/RxJS)
# ============================================================
print("\nMethod chaining:")
result = (
    df
    .query("age >= 28")
    .assign(salary_millions=lambda x: x['salary'] / 1_000_000)
    .sort_values('salary', ascending=False)
    .reset_index(drop=True)
    [['name', 'age', 'salary_millions']]
)
print(result)

# ============================================================
# CLEANUP
# ============================================================
import os
for f in ["demo_data.csv"]:
    if os.path.exists(f):
        os.remove(f)

if __name__ == "__main__":
    print("\n✅ All Pandas examples done!")
