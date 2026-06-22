import sqlite3 # used to connect database
import ollama # used to communicate with local llm
import re # regular expression

# Database Connection
conn = sqlite3.connect("student.db")
cursor = conn.cursor()

# User Input
user_query = input("\nAsk Anything: ")

# Prompt
prompt = f"""
    You are an SQLite expert.
    Database Table:
    students(student_id INTEGER, roll_no INTEGER, name TEXT, age INTEGER, course TEXT, city TEXT)

    Convert the user's request into ONLY ONE SQLite query.
    Rules:
    1. Return ONLY SQL query.
    2. No explanation.
    3. No markdown.
    4. No ```sql.
    5. Use table name students.

    User Request:
    {user_query}
    """

# LLM Call
response = ollama.chat(
    model="llama3",
    messages=[{ "role": "user", "content": prompt}]
)

sql_query = response["message"]["content"].strip()

# Cleanup
sql_query = sql_query.replace("```sql", "")
sql_query = sql_query.replace("```", "")
sql_query = sql_query.strip()

print("\nGenerated SQL:")
print(sql_query)

try:
    cursor.execute(sql_query)

    # SELECT
    if sql_query.lower().startswith("select"):
        rows = cursor.fetchall()
        print("\nResult:\n")
        if rows:
            for row in rows:
                print(row)
        else:
            print("No Data Found")

    # INSERT UPDATE DELETE
    else:
        conn.commit()
        print("\nQuery Executed Successfully")

except Exception as e:
    print("\nError:")
    print(e)

conn.close()