import requests
import json


url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    Name = data["name"]
    Username = data["username"]
    Email = data["email"]
    city = data["address"]["city"]
    Company_name = data["company"]["name"]

    print("User Information")
    print("=" * 25)
    print(f"Name: {Name}")
    print(f"Username: {Username}")
    print(f"Email: {Email}")
    print(f"City: {city}")
    print(f"Comapany Name: {Company_name}")

else:
    print("404, Resources not found !!!!")
    