# Abstract class vs Interface Vs Concrete class
from abc import *

class Payment(ABC):    #interface  contains fully abstract method
    @abstractmethod
    def initiate_payment(self):
        pass
    @abstractmethod
    def process_payment(self):
        pass

class OnlinePayment(Payment):   #Abstract class   # half imolemented method
    def initiate_payment(self):
        print("Initiating online payment....")
    @abstractmethod
    def process_payment(self):
        pass

class CCPayment(Payment):  #fully implemented method
    def process_payment(self):
        print("Processing credit card payment")
    def confirm_payment(self):
        print("Payment confirmed...")