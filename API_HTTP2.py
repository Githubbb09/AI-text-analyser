import requests
import json

url = "https://jsonplaceholder.typicode.com/users/1"
try:
    response = requests.get(url, timeout = 10)
    response.raise_for_status()

except requests.exceptions.RequestException as error:
    print("API not found!", error)

else:
    data = response.json()
    data = response.json()
    Name = data["name"]
    Username = data["username"]
    Email = data["email"]
    city = data["address"]["city"]
    Company_name = data["company"]["name"]

    results = {
        "Name" : Name,
        "Username" : Username,
        "Email" : Email,
        "City" : city,
        "Company Name" : Company_name
    }

    with open("User_report.json", "w") as f:
        json.dump(results, f, indent = 4)


