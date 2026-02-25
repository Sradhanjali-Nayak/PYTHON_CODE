# class P1:
#     def m1(self):
#         print("Parent 1 Method")
#
# class P2:
#     pass
#
# class C(P1,P2):
#     pass
#
# class C(P2,P1):
#     pass
#
# print(C.mro())
# c = C()
# c.m1()

# class A:
#     def process(self):
#         print("A process")
#
# class B:
#     def process(self):
#         print("B process")
#
#
# class C(A,B):
#     def process(self):
#         print("C process")
#
# class D(C,B):
#     def process(self):
#         print("D process")
#
# print(D.mro())
# # print(C.mro())
# # c = C()
# # c.process()
# d = D()
# d.process()



# class A:
#     def m1(self):
#         print("A method")
#
# class B(A):
#     def m1(self):
#         print("B method")
#
# class C(A,B):     #TypeError: Cannot create a consistent method resolution order (MRO) for bases A, B
#     def m1(self):
#         print("C method")
#
# print(C.mro())
# c = C()
# c.m1()

#super method
class A:
    def m1(self):
        print("A class method")

class B(A):
    def m1(self):
        print("B class method")

class C(B):
    def m1(self):
        # super().m1()
        # super(C,self).m1()
        A.m1(self)

c = C()
c.m1()
