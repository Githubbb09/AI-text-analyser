import json
import requests

try:
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    response.raise_for_status()

except requests.exceptions.Timeout:
    print("The API took too long to respond")

except requests.exceptions.HTTPError:
    print("The API returned an unsuccessful status")

except requests.exceptions.RequestException:
    print("A network-related problem occurred")

else:
    data = response.json()

    #2 counters to store complete and incomplete user count
    complete = 0
    incomplete = 0

    for user in data:
        name = user.get('name')
        email = user.get('email')
        city = user.get('address').get('city')

        #list all the missing items
        missing_items = []

        if not name:
            missing_items.append(name)
        if not email:
            missing_items.append(email)
        if not city:
            missing_items.append(city)
        
        if missing_items:
            incomplete += 1
        else:
            complete += 1
    
    print("Complete users : ", complete)
    print("Incomplete users : ", incomplete)
