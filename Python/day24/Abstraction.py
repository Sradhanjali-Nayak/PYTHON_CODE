#Abstract class
# from abc import abstractmethod,ABC
#
# class Fruit(ABC):
#     @abstractmethod
#     def taste(self):
#         pass

# without Inherit Without abstract method
# class Test:
#     pass
# t = Test()

# with Inherit Without abstract method
# from abc import ABC
# class Test(ABC):
#     pass
# t = Test()

# with Inherit With abstract method
# from abc import ABC, abstractmethod
# class Test(ABC):
#     @abstractmethod
#     def m1(self):
#         pass
# t = Test()   #TypeError

# without Inherit With abstract method
# from abc import ABC, abstractmethod
# class Test:
#     @abstractmethod
#     def m1(self):
#         pass
# t = Test()

from abc import ABC, abstractmethod
# class Vehicle(ABC):
#     @abstractmethod
#     def noOfWheels(self):
#         pass
#
# class Bus(Vehicle):
#     pass
#
# v = Vehicle()

from abc import ABC, abstractmethod
class Vehicle(ABC):
    @abstractmethod
    def noOfWheels(self):
        pass

class Bus(Vehicle):
    def noOfWheels(self):
        print("10 wheels")
    # pass

b = Bus()
