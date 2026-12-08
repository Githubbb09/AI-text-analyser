import requests 
import json

#------------------------------------------------------------------------
# creating the three functions
#------------------------------------------------------------------------

def fetch_user(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url, timeout = 10)
    response.raise_for_status()
    return response.json()

def extract_user_info(user):
    result = {
        "Name": user["name"],
        "Email": user["email"],
        "City": user["address"]["city"],
        "Company": user["company"]["name"]
    }
    return result

def display_user(info):
    print("=" * 20)
    print(info)
    print("=" * 20)

def check_json(user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    response = requests.get(url, timeout = 10)
    data = response.json()
    result = json.dumps(data, indent = 4)
    return result


user_id = int(input("Enter the user you want to check : "))
user = fetch_user(user_id)
info = extract_user_info(user)
display_user(info)

data = check_json(user_id)
print (data)