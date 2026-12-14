# all errors fixed by me

import random

students = [
    "Mihir", "Rahul", "Anjali", "Sneha", "Kiran",
    "Amit", "Priya", "Rohit", "Neha", "Vikas"
]

records = {}

for student in students:
    marks = {
        "Math": random.randint(40, 100),
        "Science": random.randint(40, 100),
        "English": random.randint(40, 100)
    }
    records[student] = marks

print("Student Report Card")
print("-" * 40)

topper = ""
highest_avg = 0

for student, subjects in records.items():
    total = sum