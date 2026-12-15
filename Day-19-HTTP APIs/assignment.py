import requests

city = input("Enter the city you want to search : ").strip()
try:
    response = requests.get("https://jsonplaceholder.typicode.com/users", params={"address.city": city}, timeout = 10) 
    response.raise_for_status()

except requests.exceptions.Timeout:
    print("The API took too long to respond")

except requests.exceptions.HTTPError:
    print("The API returned an unsuccessful status")

except requests.exceptions.RequestException:
    print("A network-related problem occurred")

else:
    data = response.json()

    if data:
        for user in data:
            print(user["name"])
            print(user["email"])
            print(user["address"]["city"])
    else:
        print(f"No user Found that lives in {city}")
    
