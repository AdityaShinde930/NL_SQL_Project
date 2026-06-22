import sqlite3
import random

conn = sqlite3.connect("student.db")
cursor = conn.cursor()
names = [
    "Rahul", "Priya", "Amit", "Sneha", "Rohan",
    "Karan", "Anjali", "Neha", "Vikram", "Pooja",
    "Arjun", "Meera", "Aditya", "Shreya", "Nikhil",
    "Sakshi", "Yash", "Tanvi", "Om", "Vedant",
    "Aryan", "Rutuja", "Akash", "Aarya", "Siddharth",
    "Kavya", "Riya", "Atharva", "Tejas", "Swati"
]

courses = ["BCA", "BSc", "BTech", "BCom", "MCA"]

cities = ["Pune","Mumbai","Nashik","Nagpur","Aurangabad","Karad"]

for i in range(1, 31):
    roll_no = 100 + i
    name = random.choice(names)
    age = random.randint(18, 25)
    course = random.choice(courses)
    city = random.choice(cities)

    cursor.execute(
        """
        INSERT INTO students
        (roll_no,name,age,course,city)
        VALUES (?,?,?,?,?)
        """,
        (roll_no,name,age,course,city)
    )

conn.commit()
conn.close()

print("30 students added successfully!")