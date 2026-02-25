# Creation of dictinary
# d = {}
# d = dict()
# d[100] = "durga"
# d[200] = "ravi"
# d[300] = "shiva"
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}  #elements in advance
# print(type(d))
# print(d)

# Access elements from dictionary
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}
# print(d[300])
# print(d[100])
# print(d[400])  #KeyError
# if 400 in d:
#     print(d[400])

# Program to Enter Name and Percentage Marks in a Dictionary and Display Information on the Screen
# d = {}
# n = int(input("Enter number of students : "))
#
# for i in range(1,n+1):
#     name = input("Enter student name : ")
#     marks = input("Enter student marks : ")
#     d[name] = marks
# print(d)

#update Dictionary
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}
# print(d)
# d[200] = "pavan"
# d[400] = "sunny"
# print(d)

#Delete data from dictionary
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}
# del d
# del d[200]
# d.clear()
# print(d)

#functions on Dictionary
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}
# print(len(d))  #3
# print(d[400])  #KeyError
# print(d.get(400))
# print(d.get(400,"default"))
# print(d.get(100,"default"))
# print(d.pop(200))
# print(d.keys())
# print(d.values())
# print(d.items())
# d1 = d.copy()
# print(d1)
# print(d)
# d1.popitem()
# print(d1)
# print(d)
# d1 = {600:"raj",700:"shilpa"}
# d.update(d1)
# print(d)
# print(d.setdefault(100))
# d.setdefault(800,"saritha")
# print(d)

# add all keys in the dictionary
# d = {100: 'durga', 200: 'ravi', 300: 'shiva'}
# print(sum(d.keys()))

# Program to find Number of Occurrences of each Letter present in the given String
# word = "python"
# d = {}
# for x in word:
#     d[x] = d.get(x,0) +1
#
# for k,v in d.items():
#     print(k,"occured",v,"times")

# Dictionary Comprehension
# print({x:x*x  for x in range(1,6)})
#
#
# d = {'alice' : 10, 'bob' :11,'alice':13,'charlie' :14}
# print(d)