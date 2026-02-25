# class Test:
#  def __init__(self):
#     print("constructor")
#  def __del__(self):
#     print("perform clean up activity")
#  def m1(self):
#     print("m1")


# class Rest:
#  def __init__(self):
#     print("constructor")
#  def __del__(self):
#     print("perform clean up activity")
#  def m1(self):
#     print("m1")
#
# t2=Rest()


class Battery:
   def power(self):
       print("Battery providing power")
class Camera:
   def capture(self):
       print("Camera capturing photo")
class Smartphone:
   def __init__(self,b,c):
       self.battery = b  # Smartphone HAS-A Battery
       self.camera = c    # Smartphone HAS-A Camera
   def use_phone(self):
       return f'{self.battery.power()} + " | " + {self.camera.capture()}'
b = Battery()
c = Camera()
phone = Smartphone(b,c)
print(phone.use_phone())