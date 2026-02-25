# a = 10
# b = 5
# sum1 = a+b
# print(sum1)
# a = 100
# b = 50
# sum1 = a+b
# print(sum1)
# def add_numbers(a,b):
#     sum1 = a+b
#     print(sum1)
# add_numbers(10,20)
# add_numbers(100,200)
# add_numbers(1000,2000)

#function without Return
# def greet(name):   #function Declaration
#     """ This function prints a greeting message """
#     print(f"Hello, {name}")
#
# greet("Radha")   #function call
# greet("Saritha")   #function call
# greet("Kailash")   #function call
# print(greet.__doc__)
# print(print.__doc__)
# # greet()   #Error
# print(greet("Kailash"))

#function with Return
# def greet(name):   #function Declaration
#     """ This function prints a greeting message """
#     return f"Hello, {name}"
#
# print(greet("Radha"))   #function call
# print(greet("Saritha"))   #function call
# print(greet("Kailash"))   #function call

# No arguments No returns value
# def myfun():
#     print("Hello")
# myfun()

# with arguments No returns value
# def myfun(name1,name2):
#     print("Hello",name1,name2)
# myfun('Radha',"Chaitra")

# with arguments with returns value
# def myfun(name1,name2):
#     return  "Hello",name1,name2
# myfun('Radha',"Chaitra")
# print(myfun('Radha',"Chaitra"))

# No arguments with return value
# def func():
#     return 10
# print(func())

#function to check number is even or odd
# def even_odd(num):
#     if num%2==0:
#         print("Even number")
#     else:
#         print("Odd number")
#
# even_odd(10)
# even_odd(13)
# even_odd(20)

#function for multiple returns
def calc(a,b):
    sum = a + b
    sub = a - b
    mul = a * b
    div = a / b
    return sum,sub,mul,div

print(calc(10,20))
x,y,z,m = calc(10,20)
print(x,y,z,m)