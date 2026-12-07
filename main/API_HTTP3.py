import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout = 10)
response.raise_for_status()

data = response.json()

user_reports = []

for user in data:
    report = {
        "Name": user["name"],
        "Email": user["email"],
        "City": user["address"]["city"],
        "Company": user["company"]["name"]
    }
    user_reports.append(report)

with open("user_report.json", "w") as f:
    json.dump(user_reports, f, indent = 4)



#--------------------------------------------------------
# Challenge code
#--------------------------------------------------------

"""data = response.json()

for user in data:
    if user["name"] == "Leanne Graham":
        print(f"Name : {user['name']}")
        print(f"Email : {user['email']}")
        print(f"City : {user['address']['city']}")
        print("==" * 20)
        break
else:
    print("User not found!!")"""
