#Deeclaration of class variable inside a class but outsoe of a methode
# class Test:
#     a = 10    #class variable
#     def __init__(self):
#         self.y = 20   #instance variable
#
# t1 = Test()
# t2 = Test()
# print(t1.a,t1.y)   #10 20
# print(t2.a,t2.y)   #10 20
# t1.a = 98
# t1.y = 198
# print(t1.a,t1.y)  #98 198
# print(t2.a,t2.y)   #10 20
# Test.a = 98
# t1.y = 198
# print(t1.a,t1.y)  #98 198
# print(t2.a,t2.y)   #98 20


# Declaration of class variable other ways
# class Test:
#     a = 10  #class variable
#     def __init__(self):
#         Test.b = 20   #class variable
#     def m1(self):
#         Test.c = 30   #class variable
#     @classmethod
#     def m2(cls):
#         cls.d1 = 40  #class variable
#         Test.d2 = 400   #class variable
#     @staticmethod
#     def m3():
#         Test.e = 50  #class variable
#
# print(Test.__dict__)
# t = Test()
# print(Test.__dict__)
# t.m1()
# print(Test.__dict__)
# t.m2()
# print(Test.__dict__)
# t.m3()
# print(Test.__dict__)


#Access class variables
# class Test:
#    a = 10  # Class variable
#    def __init__(self):
#        print(self.a)  # Access class variable via self
#        print(Test.a)  # Access class variable via class name
#    def m1(self):
#        print(self.a)  # Access class variable via self
#        print(Test.a)  # Access class variable via class name
#    @classmethod
#    def m2(cls):
#        print(cls.a)  # Access class variable via class method
#        print(Test.a)  # Access class variable via class name
#    @staticmethod
#    def m3():
#        print(Test.a)  # Access class variable via static method
# t = Test()
# t.m1()
# t.m2()
# t.m3()
# print(Test.a)  # Access class variable via class name
# print(t.a)     # Access class variable via instance

# class Test:
#     a = 777 #class variable
#     @classmethod
#     def m1(cls):
#         cls.a = 888  #modify class variable value
#     @staticmethod
#     def m2():
#         Test.a = 999 #modify class variable value
#         print(Test.a)
# print(Test.a)  #777
# Test.m1()
# print(Test.a)   #888
# Test.m2()
# print(Test.a)
# Test.a = 200000
# print(Test.a)

# class Test:
#     a = 10
#     def m1(self):
#         self.a  = 888
# t = Test()
# t.m1()
# print(Test.a)  #10
# print(t.a)  #888

#Deleting class variable
# class Test:
#     a = 10
#     def m1(self):
#         # del Test.a
#         pass
# print(Test.__dict__)
# t = Test()
# # t.m1()
# del Test.a
# print(Test.__dict__)

class Test:
    a = 10

t1 = Test()
del t1.a   #AttributeError