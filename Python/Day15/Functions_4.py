#Recursive functions
# def countdown(n):
#     if n==0:
#         print("Time up!")
#         return
#     print(n)
#     countdown(n-1)
#
# countdown(500)


#factorial of a number
# 5! = 5*4*3*2*1
# def factorial(n):
#     if n== 0 or n==1:
#         result = 1
#     else:
#         result = n*factorial(n-1)   #5 4 3 2 1 0
#     return result

# print(factorial(10))

#lambda functions
#square of a number
# def square(n):
#     return n*n
#
# print(square(10))
# s = lambda n:n*n
# print(s(10))
# print(s(1000))

#sum of 2 given numbers
# s = lambda a,b:a+b
# print(s(10,20))
#
# #biggest of 2 given values
# s = lambda a,b:a if a>b else b
# print(s(10,20))
# print(s(1000,20))

#filter function
# filter(function,sequemnce)
# I = [0,5,10,15,20,25,30]
#normal function
# def is_even(x):
#     if x%2==0:
#         return True
#     else:
#         return False

# print(list(filter(is_even,I)))
# print(list(filter(lambda x:x%2==0,I)))
# print(list(filter(lambda x:x%2!=0,I)))

#extract employees with salary > 50,000
# employees = [{'name': 'Alice', 'salary': 60000}, {'name': 'Bob', 'salary': 40000}]
# print(list(filter(lambda emp:emp["salary"]>50000,employees)))

#map function
# I = [0,5,10,15,20,25,30]
# def doubleit(x):
#     return 2*x
# print(list(map(doubleit,I)))

# print(list(map(lambda x:2*x,I)))
# Convert Celsius to Fahrenheit
# celsius = [10,20,30,40]
# print(list(map(lambda c:(c*9/5)+32,celsius)))

#reduce function
# Caluclate total revenue
from functools import reduce
# sales = [100,200,300,400,500]   #1500
# print(reduce(lambda x,y:x+y,sales))
