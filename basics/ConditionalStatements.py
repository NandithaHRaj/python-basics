cars=['audi','bmw','benz','toyota']
for car in cars:
    if car == 'bmw':
        print(car.upper())
    else:
        print(car.title())
#in -> checks if the val is in the list
print('benz' in cars)
#not in -> checks if val no in the list
if 'subaru' not in cars:
    print('subaru is not in the list!')
#if-else
n=3
if n%2 == 0:
    print('{n} is Even.')
else:
    print(f'{n} is Odd.')
#if-elif chain
age=4
if age < 4:
    price=0
elif age < 18:
    price=25
else:
    price=40
print(f'The admission fee is {price}.')
#NOTE: In elif chain last else bloack can be omitted
#check if list empty before looping
colors=[]
if colors:
    for color in colors:
        print(color)
else:
    print('List is empty!')
#Multiple lists
cities=['California','Newyork','Austin']
citiesOfUSA=['California','Newyork','Chicago','Los Angeles','Austin']
for city in cities:
    if city in citiesOfUSA:
        print(f'{city} is a City in USA!')
    else:
        print(f'{city} is not in USA.')