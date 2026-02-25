# #Composition
# # Create an object inside another class
# class Battery:
#     def power(self):
#         return "Battery providing power"
# class Camera:
#     def capture(self):
#         return "Camera capturing photo"
#
# class smartphone:
#     def __init__(self):
#         self.battery = Battery()
#         self.camera = Camera()
#     def use_phone(self):
#         return self.battery.power() + '|' + self.camera.capture()
#
# phone = smartphone()
# print(phone.use_phone())
#
# # Passing as object reference as an argument
# class Battery:
#     def power(self):
#         return "Battery providing power"
# class Camera:
#     def capture(self):
#         return "Camera capturing photo"
#
# class smartphone:
#     def __init__(self,b,c):
#         self.battery = b
#         self.camera = c
#     def use_phone(self):
#         return self.battery.power() + '|' + self.camera.capture()
#
# b = Battery()
# c = Camera()
# phone = smartphone(b,c)
# print(phone.use_phone())
#
#
# # Wrong way (Direct access)
# class Battery:
#     def power(self):
#         return "Battery providing power"
# class Camera:
#     def capture(self):
#         return "Camera capturing photo"
#
# class smartphone:
#     def use_phone(self):
#         return self.Battery.power() + '|' + self.Camera.capture()
#
# phone = smartphone()
# print(phone.use_phone())

#Inheritance
class Phone:
    def call(self):
        return "Making a call"

class SmartPhone(Phone):
    def browse_internet(self):
        return "Browsing Internet"

s = SmartPhone()
print(s.call())
print(s.browse_internet())