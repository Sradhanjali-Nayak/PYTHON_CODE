# Overriding
class RBI:
    def rateOfInterest(self):
        return 10

class ICICI(RBI):
    def rateOfInterest(self):
        return super().rateOfInterest()-2    #8

class HDFC(RBI):
    def rateOfInterest(self):
        return super().rateOfInterest()-4  #6

print(ICICI().rateOfInterest())
print(HDFC().rateOfInterest())

#Constructor Overriding
# class RBI:
#     def __init__(self):
#         print(10)
#
# class ICICI(RBI):
#     def __init__(self):
#         print(8)   #8
#
# class HDFC(RBI):
#     def __init__(self):
#         print(6)  #6
#
# print(ICICI())
# print(HDFC())
