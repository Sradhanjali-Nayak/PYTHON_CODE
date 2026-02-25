#single inheritance
# class P:
#     def m1(self):
#         print("Parent Method")
# class C(P):
#     def m2(self):
#         print("Child Method")
# c = C()
# c.m1()
# c.m2()

#multi level inheritance
# class P:
#     def m1(self):
#         print("Parent Method")
# class C(P):
#     def m2(self):
#         print("Child Method")
# class CC(C):
#     def m3(self):
#         print("Sub Child Method")
# cc = CC()
# cc.m1()
# cc.m2()
# cc.m3()

# Hierarchial Inheritance
# class P:
#     def m1(self):
#         print("Parent Method")
# class C1(P):
#     def m2(self):
#         print("Child1 Method")
# class C2(P):
#     def m3(self):
#         print("Child2 Method")
# class C3(P):
#     def m4(self):
#         print("Child3 Method")
#
# c1 = C1()
# c1.m1()
# c1.m2()
# c2 = C2()
# c2.m1()
# c2.m3()
# c3 = C3()
# c3.m1()
# c3.m4()

#Multiple Inheritance
# class P1:
#     def m1(self):
#         print("Parent1 method")
#
# class P2:
#     def m2(self):
#         print("Parent2 method")
#
# class C(P1,P2):
#     def m3(self):
#         print("Child method")
#
# c = C()
# c.m1()
# c.m2()
# c.m3()

#Dimaond problem
# class P1:
#     def m1(self):
#         print("Parent1 method")
#
# class P2:
#     def m1(self):
#         print("Parent2 method")
#
# class C(P1,P2):
#     def m3(self):
#         print("Child method")
#
# c = C()
# c.m1()

# Hybrid inheritnace
# class Vehicle:
#     def start(self):
#         print("Vehicle started")
# #single inheritnace
# class Car(Vehicle):
#     def driver(self):
#         print("Casr is driving")
# #Multiple inheritnace
# class Bike(Vehicle):
#     def ride(self):
#         print("Bike is riding")
# # multiple+multilevel
# class Flying(Car,Bike):
#     def fly(self):
#         print("Flying")

#cyclic inheritnace
#same class
# class A(A):
#     pass

# different classes
# class A(B):
#     pass
# class B(A):
#     pass

