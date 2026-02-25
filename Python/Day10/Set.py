#Creation of a set
# s = set()  #empty set
# s = {10,10.5,True,"Welcome","c",10+50j,10,True,0,1}   #elements in advance
# print(len(s))
# s = eval(input("Enter Set : "))  #Dynamic way
# ss = "Learning python is very easy"
# s = set(ss.split())
# s = set(range(11))
# print(type(s))
# print(s)

#functions on set
# s = {10,20,30}
# print(len(s))  #3
# s.add(40)
# i = [40,50,60,70]
# s.update(i,range(10))
# s1 = s.copy()
# print(s.pop())
# s.remove(30)
# s.remove(300)   #KeyError
# s.discard(300)
# s.clear()
# print(s)
# print(s1)

# Mathematical operations on set
# x = {10, 20, 30, 40}
# y = {30, 40, 50, 60}
#
# print(x.union(y))
# print(x|y)
#
# print(x.intersection(y))
# print(x&y)
#
# print(x.difference(y))
# print(x-y)
# print(y-x)
#
# print(x.symmetric_difference(y))
# print(x^y)

#membeship operators
# x = {10, 20, 30, 40}
# print(50 in x)  #False
# print(50 not in x)  #True

#set comprehension
# {expression for ele in sequence if condition}
# s = list({x*x for x in range(10) if x%2==0})
# s.sort()
# print(set(s))

#set will not indexing and slicing
# x = {10, 20, 30, 40}
# s[0]
# s[2:3]

#Duplicate are eleiminated
# list = [10,10,20,20,30,30,40]
# print(set(list))







