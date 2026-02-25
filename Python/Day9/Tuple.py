# Creation of tuple
# t=()  #empty tuple
# t=(10,)   #single valued
# t=10,   #single valued
# t=(10,10.5,True,"Welcome","c",10+50j)  #elements in advance
# t=10,10.5,True,"Welcome","c",10+50j  #elements in advance
# t=eval(input("Enter Tuple : "))    #Dynamic way
# t= tuple(range(10))   #TypeCasting
# s = "Learning Python is very easy"
# t = tuple(s.split())
# print(type(t))
# print(t)

#Accesing elemnst in Tuple
# t = (10,10.5,True,"welcome","c",10+50j)
# print(t[3])
# print(t[-3])
# print(t[-30])
# # print(t[30])
# print(t[2:5])
# print(t[2:5:-1])
# print(t[::-1])
# print(tuple(reversed(t)))

# Tuple vs immutability
# t = (10,10.5,True,"welcome","c",10+50j)
# t[3] = "python"

# Mathematical Opeartions
# t1  = (10,20,30)
# t2  = (100,200,300)
# t3 = t1+t2
# print(t3)
# # print(t1)
# # print(t2)
# print(t3*3)

# Functions on Tuple
# t = (10,10.5,True,"welcome","c",10+50j,10)
# t = (10, 20, 30, 20, 40, 50, 20)
# print(len(t))  #7
# print(t.count(10))
# print(t.index(10+50j))
# print(t.index(10+500j))   #ValueError
# print(tuple(sorted(t)))
# print(min(t))
# print(max(t))

# Tuple packing and Tuple Unpacking
# a = 10
# b = 20
# c = 30
# t = a,b,c  #Tuple Packing
# print(t)
# # d,e,f = t   #Tuple Unpacking
# d,e = t   #Tuple Unpacking
# print(d)
# print(e)
# print(f)

#Tuple comprehension
words=("Rock","Kane","Batista","Bigshow")
s = (item[0] for item in words)
# print(tuple(s))
# print(type(s))  #<class 'generator'>

# t = (10,10,10.5,True,"welcome","c",10+50j)
# print(len(set(t)))
# list = []
#
# for ele in t:
#     if ele not in list:
#         list.append(ele)
# print(list)
# print(len(list))

# print(len([list.append(ele)  for ele in t  if ele not in list]))