import json

progress = {
    "course": "AI Engineering",
    "completed_days": 14,
    "topics": ["Python", "Functions", "APIs", "JSON"],
    "currently_learning": "JSON files"
}

# #1
with open("progress.json", "w") as file:
    json.dump(progress, file, indent = 5)

# #
with open("progress.json", "r") as file:
    content =  json.load(file)

# #3
print(content["course"])

# #4
content["completed_days"] = content["completed_days"] + 1

# #5
content["topics"].append("File_Handling")

# #6
content["currently_learning"] = "Python File Handling"

with open("progress.json", "w") as file:
    json.dump(content, file, indent = 4)