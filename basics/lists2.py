months=['jan','feb','mar','apr']
for month in months:
   print(month)
#range() for iterating number list, upperlimit exclusive
for value in range(1,5):
  print(value)
#just the upperlimit - upperlimit inclusive
for value in range(2):
  print(value)
#using range to make a list
numbers=list(range(3))
print(numbers)
#range function starts at first parama(2 here) and adds third param to it(2 here) until it passed second param(11 here)
even=list(range(2,11,2))
print(even)
#Problem : Create a list of squares of numbers form 1 to 5
squares=[]
for value in range(1,6):
  squares.append(value ** 2)
print(squares)
#min,max,sum on a list
nums=[1,2,3,4,5]
print(min(nums))
print(max(nums))
print(sum(nums))
#List comprehensions
doubles=[val*2 for val in range(1,5)]
print(doubles)
#slicing a list -> list[start:end] - end exclusive
colors=['red','blue','green','yellow']
print(colors[0:2])
print(colors[:1])
print(colors[3:])
print(colors[:0])
print(colors[-2:])
print(colors[:-2])
print(colors[0:3:2])
#Looping through a slice
for color in colors[:2]:
  print(color)
#List copy [:]
basic_colors=colors[:]
print(basic_colors)
basic_colors.append('orange')
print(basic_colors)
print(colors)
#Tuples - Immutable lists , use (a,b) instead of []
dimensions=(200,300)
#dimensions[0]=250 - error
print(dimensions[0])
print(dimensions[1])
for dimension in dimensions:
  print(dimension)
dimensions=(300,400)
print("Modified dimensions:")
for dimension in dimensions:
  print(dimension)