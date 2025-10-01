# student_bio.py

students = [
    {"name": "Alice", "age": 20, "major": "Computer Science"},
    {"name": "Bob", "age": 21, "major": "Mechanical Engineering"},
    {"name": "Charlie", "age": 22, "major": "Business"},
    {"name": "David", "age": 19, "major": "Electrical Engineering"},
    {"name": "Eve", "age": 20, "major": "Mathematics"},
]

for s in students:
    print(f"Student Name: {s['name']}\nAge: {s['age']}\nMajor: {s['major']}\n")
