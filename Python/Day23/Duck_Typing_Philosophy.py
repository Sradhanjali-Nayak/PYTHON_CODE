#Duck Typing Philosophy
# class Duck:
#     def talk(self):
#         print('Quack...Quack')
#
# class Dog:
#     def talk(self):
#         print('Bow...Bow')
#
# class Cat:
#     def talk(self):
#         print('Meow..Meow')
#
#
# def f1(obj):
#     obj.talk()
#
# I = [Duck(),Dog(),Cat()]
# for obj in I:
#     f1(obj)

class Duck:
    def talk(self):
        print('Quack...Quack')

class Dog:
    def bark(self):
        print('Bow...Bow')

def f1(obj):
    if hasattr(obj,"talk"):
        obj.talk()
    elif hasattr(obj,"bark"):
        obj.bark()

d1 = Duck()
f1(d1)

d2 = Dog()
f1(d2)










