import json

students = [
    {"name": "Manan", "age": 22, "course": "Python"},
    {"name": "Rahul", "age": 25, "course": "Java"},
    {"name": "Neha", "age": 24, "course": "AI"}
]

with open("students.json", "w") as file:
    json.dump(students, file, indent = 4)

with open("students.json", "r") as file:
    content = json.load(file)

new_student = {"name": "Amit", "age": 20, "course": "Python"}

content.append(new_student)

for student in content:
    print("Name : ", student["name"])
    print("Age : ", student["age"])
    print("Course : ", student["course"])
    print("==" * 20)

with open("students.json", "w") as file:
    json.dump(content, file, indent = 4)