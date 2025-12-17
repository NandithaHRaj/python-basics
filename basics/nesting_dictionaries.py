#A list of dictionaries
user1 = {'name':'sid','country':'spain'}
user2 = {'name':'bob','country':'Thailand'}
users = [user1, user2]
for user in users:
    print(user)
#A list in a dictionary
fav_hobbies = {
    'bob': ['dancing','reading','singing'],
    'sarah': ['gardening','crocheting']
}

for name, hobbies in fav_hobbies.items():
    print(f"{name.title()}'s favourite hobbies are:")
    for hobby in hobbies:
        print(f'{hobby.title()}')
#A dictionary in a dictionary
print('\nSTRANGER THINGS CAST')
stranger_things_cast = {
    "Eleven": {
        "first_name": "Millie",
        "last_name": "Bobby Brown",
        "age": 20
    },
    "Mike Wheeler": {
        "first_name": "Finn",
        "last_name": "Wolfhard",
        "age": 21
    },
    "Dustin Henderson": {
        "first_name": "Gaten",
        "last_name": "Matarazzo",
        "age": 21
    },
    "Lucas Sinclair": {
        "first_name": "Caleb",
        "last_name": "McLaughlin",
        "age": 23
    },
    "Will Byers": {
        "first_name": "Noah",
        "last_name": "Schnapp",
        "age": 20
    },
    "Max Mayfield": {
        "first_name": "Sadie",
        "last_name": "Sink",
        "age": 22
    },
    "Jim Hopper": {
        "first_name": "David",
        "last_name": "Harbour",
        "age": 49
    },
    "Joyce Byers": {
        "first_name": "Winona",
        "last_name": "Ryder",
        "age": 52
    }
}

for castname, userinfo in stranger_things_cast.items():
    print(f'CastName:{castname.title()}')
    full_name = f'{userinfo['first_name']} {userinfo['last_name']}'
    age = userinfo['age']
    print(f'FullName: {full_name.title()}')
    print(f'Age: {age}')