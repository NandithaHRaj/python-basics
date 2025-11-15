#[] indicate lists separated by commas
weeks=["mon","tue","wed","thu","fri","sat","sun"]
print(weeks)
#Access by index
print(weeks[0])
# index -1 returns last element ; -2,-3 returns second, third last and so on..
print(weeks[-1])
print(weeks[-4])
message=f'I will go to office on {weeks[0].title()}.'
print(message)
#Modify the list
weeks[-1]='restday'
print(weeks)
#append a new element
weeks.append("just_another_day")
print(weeks)
#insert() -> shifts every other element by 1 to the right
weeks.insert(8,"next_day")
print(weeks)
#delete an item from list, if index known
del weeks[8]
print(weeks)
#pop() - removes the last element of the list
print(weeks.pop())
#pop(0) by index
print(weeks.pop(0))
#NOTE : Use del to remove, use pop to use the element after deletion
#remove() -> removes element by value , if duplicates removes only once
day='sat'
weeks.remove(day)
print(weeks)
print(f'I dont like to work on a {day}!')
#sort() -> sorts alphabetically permanently
weeks.sort()
print(weeks)
#sort in reverse alphabetic order permanently
weeks.sort(reverse=True)
print(weeks)
#sorted() -> sorts temporarily, doest affect the original list
#can be used with reverse;sorted(letters,reverse=True)
letters=['c','b','a']
print(letters)
print(sorted(letters,reverse=True))
print(letters)
#reverse() -> doesn't sort just reverses the list
letters.reverse()
print(letters)
#len -> counts number of elemnts
print(len(letters))