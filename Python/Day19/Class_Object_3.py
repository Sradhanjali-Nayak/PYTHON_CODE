#Instnace Method
# class Test:
#     def __init__(self,a,b):
#         self.a = a  #instance variables
#         self.b = b
#     def m1(self):   #instnace method
#         print(self.a)
#         print(self.b)
#     def m2(self):
#         self.m1()
#
# t1 = Test(10,20)
# t1.m1()
# t1.m2()

#Getter and Setter methods
# class Test:
#     def m1(self,a):  #setter method
#         self.a = a
#     def m2(self):  #Getter method
#         return self.a
#
# t = Test()
# t.m1(10)
# x = t.m2()
# print(x)

# class method
# class Test:
#     a = 10  #class variable
#     @classmethod
#     def m1(cls):  #class method
#         x = Test.a
#         print(x)
#
# Test.m1()
# t = Test()
# t.m1()

#static methods
# class Test:
#     @staticmethod
#     def add(x,y):
#         print(x+y)
#     @staticmethod
#     def prod(x,y):
#         print(x*y)
# Test.add(10,20)
# Test.prod(100,200)
# t = Test()
# t.add(20,30)
# t.prod(200,300)

# netsed class or inner class
# class Outer:
#     def __init__(self):
#         print("Outer class object creation")
#     class inner():
#         def __init__(self):
#             print("Inner class object creation")
#         def m1(self):
#             print("Inner class method")
# o = Outer()
# i = o.inner()
# i.m1()

# i = Outer().inner()
# i.m1()

# Outer().inner().m1()

#garbage collector
import gc
print(gc.isenabled())
gc.disable()
print(gc.isenabled())
gc.enable()
print(gc.isenabled())

class Test:
    def __call__(self,x,y):
        return x*y
t = Test()
print(t(10,20))