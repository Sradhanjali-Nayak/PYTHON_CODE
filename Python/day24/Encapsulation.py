# class Test:
#     x = 10  #public
#     _y = 20  #protected
#     __z = 30  #private
#     def m1(self):
#         print(Test.x)
#         print(Test._y)
#         print(Test.__z)
#
# t = Test()
# # t.m1()
#
# print(Test.x)
# print(Test._y)
# # print(Test.__z)
#
# print(Test._Test__z)
# print(t._Test__z)

# class Student:
#     def __init__(self):
#         self.name = "John"
#         self.rollno = 10
#
#     def __str__(self):
#         return 'This is Student with Name: {} and Rollno: {}'.format(self.name, self.rollno)
# 
# s = Student()
# print(s)

# str() vs repr()
# import datetime
# time = datetime.datetime.now()
# print(type(time))
#
# s_str = str(time)
# print(s_str)
# print(type(s_str))
#
# d_str = eval(s_str)
# print(d_str)
#
# s_str = repr(time)
# print(s_str)
# print(type(s_str))
#
# d_str = eval(s_str)
# print(d_str)
# print(type(d_str))
