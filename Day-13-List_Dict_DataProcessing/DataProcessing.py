
def get_all_names(users):
    names = []
    for user in users:
        name = user["name"]
        names.append(name)
    return names

def get_adults(users):
    age = []                                 #helps to retrieve all the names that are above certain age
    for user in users:
        if user["age"] >= 21:
            age.append(user["name"])
    return age

    """for user in users:
        if user["age"] >= 21:                #the return inside the if loop stops after retrieving the first name it completely stops
            return user["name"]
    return None"""
    
    

def get_user_city(users, city):
    matched_user = []
    for user in users:
        if user["city"] == city:
            matched_user.append(user)
    return matched_user

def average_age(users):
    total = 0
    total_users = len(users)

    for user in users:
        total = total + user["age"]

    return total/total_users

users = [
    {"name": "Manan", "age": 22, "city": "Mumbai"},
    {"name": "Rahul", "age": 25, "city": "Delhi"},
    {"name": "Amit", "age": 20, "city": "Pune"},
    {"name": "Neha", "age": 24, "city": "Mumbai"},
    {"name": "Priya", "age": 19, "city": "Delhi"}
]

Name = get_all_names(users)
adult_users = get_adults(users)
City = get_user_city(users, "Mumbai")
Average = average_age(users)

print(Name)
print(adult_users)
print(City)
print(Average)