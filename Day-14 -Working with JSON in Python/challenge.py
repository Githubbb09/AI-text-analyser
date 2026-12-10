import json

student = {
    "name": "Manan",
    "age": 22,
    "course": "AI Engineering",
    "completed_days": 13,
    "is_learning": True
}

# #1
student_json = json.dumps(student, indent = 4)

# #2
print(student_json)

# #3
student = json.loads(student_json)

# #4
print(student["name"])

# #5
student["completed_days"] = 14

# #6
final_json = json.dumps(student, indent = 4)
print(final_json)
print(final_json[0])
