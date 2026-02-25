# try-except
# print("this is starting point of program")
# try:
#     print(x)
# except:
#     print("Exception Occured")
# print("this is end of program")


# print("this is starting point of program")
# try:
#     print(10/0)
# except:
#     print("Exception Occured")
# print("this is end of program")

# print("this is starting point of program")
# try:
#     # print(10/0)
#     # print(x)
#     print(10+"ten")
# except ZeroDivisionError:
#     print("Zero Division error occured")
# except NameError:
#     print("Name error occured")
# except:
#     print("Exception Occured")
# print("this is end of program")

# print("this is starting point of program")
# try:
#     # print(10/0)
#     print(x)
#     # print(10+"ten")
# except (ZeroDivisionError,NameError):
#     print("Zero Division error or Name Error occured")
# except:
#     print("Exception Occured")
# print("this is end of program")


# print("this is starting point of program")
# try:
#     print(10/0)
#     # print(x)
#     # print(10+"ten")
# except (ZeroDivisionError,NameError) as msg:
#     print(msg)
# except:
#     print("Exception Occured")
# print("this is end of program")


# try-except-finally
# print("this is starting point of program")
# try:
#     # print(10/0)
#     print("10")
#     # print(x)
#     # print(10+"ten")
# except (ZeroDivisionError,NameError) as msg:
#     print(msg)
# except:
#     print("Exception Occured")
# finally:
#     print("this is end of program")


import os
print("this is starting point of program")
try:
    # print(10/0)
    print("10")
    os._exit(0)
    # print(x)
    # print(10+"ten")
except (ZeroDivisionError,NameError) as msg:
    print(msg)
except:
    print("Exception Occured")
finally:
    print("this is end of program")

