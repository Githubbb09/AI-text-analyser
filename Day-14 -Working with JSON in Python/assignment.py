import json

json_data = '''
{
    "name": "Rahul",
    "age": 25,
    "city": "Delhi",
    "skills": ["Python", "SQL", "Java"]
}
'''

py_dict = json.loads(json_data)

print("Name : ",py_dict["name"])
print("Age : ",py_dict["age"])

print("Skills:")
for skill in py_dict["skills"]:
    print(skill)

py_dict["skills"].append("AI Engineering")
print("Updated Skills : ")
print(py_dict["skills"])