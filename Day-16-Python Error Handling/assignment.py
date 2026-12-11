import json

try:
    with open("progress.json", "r") as file:
        content = json.load(file)
        print("Course: ", content["course"])
        print("Completed_days: ", content["completed_days"])

except FileNotFoundError:
    print("file is missing, file not found!!")

except json.JSONDecodeError:
    print("incorrect JSON format")

else:
    print ("program runs successfully")