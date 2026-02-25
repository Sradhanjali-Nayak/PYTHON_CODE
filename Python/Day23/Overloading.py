#Opearator Overloading
# print(10+20)
# print("micro"+"soft")
# print(10*20)
# print("microsoft"*3)

#Opearator Overloading on objects
# class Book:
#     def __init__(self,pages):
#         self.pages = pages
#     def __add__(self, other):
#         return self.pages+other.pages
#     def __mul__(self, other):
#         return self.pages * other.pages
#
# b1 = Book(100)
# b2 = Book(200)
# print(b1+b2)   #b1.__add__(b2)
# print(b1*b2)   #b1.__mul__(b2)


#Method Overloading
# class Test:
#     def m1(self):
#         print("No Arg Method")
#
#     def m1(self,a):
#         print("One Arg Method")
#
#     def m1(self,a,b):
#         print("Two Arg Method")
#
# t1 = Test()
# t1.m1(10,20)

# #Variable number of Arguments
# class Test:
#     def m1(self,*a):
#         print(a)
#
# t = Test()
# t.m1()
# t.m1(1)
# t.m1(2,3)

#Default Arguments
# class Test:
#     def m1(self,a=None,b=None,c=None):
#         print(a,b,c)
#
# t = Test()
# t.m1()
# t.m1(1)
# t.m1(2,3)






