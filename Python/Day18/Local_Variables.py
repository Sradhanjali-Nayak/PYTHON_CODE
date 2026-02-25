#creation of local variables
# class Test:
#     def m1(self):
#         a = 1000   #local variables
#         print(a)
#     def m2(self):
#         # print(a)  #NameError
#         b = 2000
#         print(b)
#
# t = Test()
# t.m1()
# t.m2()

i,j=15,25   # global variables
class MyClass:
   a,b=10,20   # class variables
   def add(self,x,y):
       print(x+y)  #x, y are local variables
       print(self.a+self.b)  # a, b are class variables
       print(i+j)   # i, j are global variables
mc=MyClass()
mc.add(100,200)