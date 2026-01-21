import sqlite3
import pandas as pd
import numpy as np

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    marks INTEGER
)
""")
conn.commit()

cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Rahul", 78))
cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Asha", 45))
cursor.execute("INSERT INTO students (name, marks) VALUES (?, ?)", ("Amit", 32))
conn.commit()

df = pd.read_sql_query("SELECT * FROM students", conn)

print("\nStudent Data:")
print(df)

df["Result"] = df["marks"].apply(lambda x: "Pass" if x >= 40 else "Fail")

print("\nResult:")
print(df)

conn.close()