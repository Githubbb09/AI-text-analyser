
def find_oldest_user(users):
    if len(users) == 0:
        return None
    
    oldest = users[0]
    for user in users:
        if user["age"] > oldest["age"]:
            oldest = user
    return oldest

users = [
    {"name": "Manan", "age": 22, "city": "Mumbai"},
    {"name": "Rahul", "age": 25, "city": "Delhi"},
    {"name": "Amit", "age": 20, "city": "Pune"},
    {"name": "Neha", "age": 24, "city": "Mumbai"},
    {"name": "Priya", "age": 19, "city": "Delhi"}
]

print(find_oldest_user(users))