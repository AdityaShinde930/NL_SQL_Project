import sqlite3

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM students")

print(cursor.fetchone())
conn.close()