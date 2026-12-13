import sqlite3
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).parent
PANDAS_DIR = BASE_DIR.parent / "week01-pandas"

# print(__file__)
print(Path(__file__).parent)

conn = sqlite3.connect(BASE_DIR / "finance.db")

actuals = pd.read_csv(PANDAS_DIR/"actuals.csv")
budget = pd.read_csv(PANDAS_DIR/"budget.csv") 

# print(budget)

actuals.to_sql("actuals", conn, if_exists= "replace", index=False)
budget.to_sql("budget", conn, if_exists="replace", index=False)

def run(sql):
    print(pd.read_sql_query(sql, conn))
    print()

# INNER JOIN: sadece iki tabloda da olan satırlar
run("""
SELECT a.month, a.region, a.account, a.actual, b.budget
FROM actuals AS a
INNER JOIN budget AS b
    ON  a.month   = b.month
    AND a.region  = b.region
    AND a.account = b.account
""")

# LEFT JOIN: actuals'taki bütün satırlar
run("""
SELECT a.month, a.region, a.account, a.actual, b.budget
FROM actuals AS a
LEFT JOIN budget AS b
    ON  a.month   = b.month
    AND a.region  = b.region
    AND a.account = b.account
""")
run("""
SELECT b.month, b.region, b.account, a.actual, b.budget
FROM actuals AS a
RIGHT JOIN budget AS b
    ON  a.month   = b.month
    AND a.region  = b.region
    AND a.account = b.account
""")
conn.close() 

# I will start it now 

# print(budget)