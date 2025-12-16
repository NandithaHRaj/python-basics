person = { 'username' : 'sammy' , 'first':'sam', 'last':'altman'}
for key, value in person.items():
    print(f'\nKey: {key}')
    print(f'Value: {value}')
fav_city = {'sam':'newyork','elvis':'California','bob':'vegas','alice':'vegas'}
people = {'sam','bob'}
for name in fav_city.keys():
    print(f'\nHi {name.title()},')
    if name in people:
        city = fav_city[name].title()
        print(f'I see you like {city}!')
#Looping in sorted order of keys
print('Names in aplhabetical order.')
for name in sorted(fav_city.keys()):
    print(f'{name.title()}')
#Looping through all values
print("These are people's favourite cities!")
for city in fav_city.values():
    print(f'{city.title()}')
#set is a collection of unique elements
print("These are people's favourite cities with no duplicates!")    
for city in set(fav_city.values()):
    print(f'{city.title()}')