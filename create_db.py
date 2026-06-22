import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT NOT NULL,
    roll_no INTEGER UNIQUE NOT NULL,
    name TEXT NOT NULL CHECK(length(name) >= 2),
    age INTEGER CHECK(age >= 18 AND age <= 30),
    course TEXT NOT NULL,
    city TEXT NOT NULL
)
""")

conn.commit()
conn.close()

print("Database and students table created successfully!")