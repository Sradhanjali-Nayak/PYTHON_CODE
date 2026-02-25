# class TyrePunctureError(Exception):
#     def __init__(self,msg = "Tyre is pucntured! please check and replace"):
#         super().__init__(msg)
#
# def check_tyre(status):
#     if status == "punctured":
#         raise TyrePunctureError()
#     else:
#         print("Tyre is in good condition")
#
# try:
#     check_tyre("punctured")
# except TyrePunctureError as e:
#     print(f"Error: {e}")

# from collections.abc import Awaitable


class TooYoungException(Exception):
    def __init__(self,msg):
        super().__init__(msg)

class TooOldException(Exception):
    def __init__(self,msg):
        super().__init__(msg)

age = int(input("Enter Age : "))
if age>60:
    raise TooOldException("you crossed marriage age")
elif age<18:
    raise TooYoungException("You are very young wait for some time to get match soon")
