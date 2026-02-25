#Instance variables creation inside constructor
# class Test:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#
# print(Test(10,20).__dict__)
# print(Test(100,200).__dict__)
# print(Test(1000,2000).__dict__)

#Instance variables creation Instance Method
# class Test:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def m1(self,c):
#         print(self.a)
#         self.c = c
#
# t = Test(10,20)
# t.m1(200)
# print(t.__dict__)

# # Instance variables creation outside of a class
# class Test:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def m1(self,c):
#         print(self.a)
#         self.c = c

# t = Test(10,20)
# t.m1(200)
# print(t.__dict__)
# t.d = 300
# print(t.__dict__)

# # Access instance variable
# class Test:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def m1(self):
#         print(self.a)
#         print(self.b)
#
# t = Test(10,20)
# print(t.a)
# print(t.b)
# t.m1()

# Deleting instance variable
# class Test:
#     def __init__(self,a,b):
#         self.a = a
#         self.b = b
#     def m1(self):
#         del self.a
#
# t = Test(10,20)
# print(t.__dict__)
# t.m1()
# print(t.__dict__)
# del t.b
# print(t.__dict__)

class Test:
    def __init__(self,a,b,c):
        self.a = a
        self.b = b
        self.c = c

t1 = Test(10,20,30)
t2 = Test(100,200,300)
del t1.a
print(t1.__dict__)
print(t2.__dict__)