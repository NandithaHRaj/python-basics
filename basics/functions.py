def greet(name):
    """Greets user!"""
    print(f'Hello {name.title()}!')
greet('everyone')
def user_info(name,country='london'):
    print(f'{name.title()} is from {country.title()}!')
user_info(name='pablo',country='spain')
user_info(name='peter')
#return values from a function
def getfullname(first,last,middle=''):
    """Return fullname"""
    fullname = f'{first.title()} {middle.title()} {last.title()}'
    return fullname
fullname = getfullname('nancy','wheeler')
print(fullname)
fullname = getfullname('millie','brown','bobby')
print(fullname)
#function returning a dictionary
def build_person(first_name,last_name,book,age=None):
    """Returns a dictionary of information about a person."""
    person = {'first':first_name,'last':last_name,'book_name':book}
    if age:
        person['age'] = age
    return person
author = build_person('Toshikazu','Kawaguchi','Before the coffee gets cold.')
print(author)


