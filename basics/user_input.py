#input() accepts input from user in the form of a string
message = input("Tell me your Name:")
print(f'Hello {message}!')
prompt = "Tell me your Country:"
prompt += "And your City:"
msg = input(prompt)
print(f'You Country and City is {msg}')
unconfirmed_users = ['alice','bob','lucas','will']
confirmed_users = []
while unconfirmed_users:
    current_user = unconfirmed_users.pop()
    print(f'Verifying user: {current_user.title()}')
    confirmed_users.append(current_user)
for user in confirmed_users:
    print(f'{user.title()}')
#remove multiple instances of a specific value
pets = ['dog','cat','frog','rat','cat','pig']
while 'cat' in pets:
    pets.remove('cat')
print(pets)
#Filling a dictionary with user input
poll_active=True
eligible_voters={}
while poll_active:
    name=input('What is your name?')
    eligibility=int(input('what is your age?')) > 18
    eligible_voters[name] = eligibility
    repeat=input('Any other person willing to vote?(y/n)')
    if repeat  == 'n':
        poll_active = False
print('Poll results')
for name,eligible in eligible_voters.items():
    if eligible:
        print(f'{name} is eligible to vote!')


