#Local and Global variables
# global_var = 20   #global variable
# def func1():
#     local_var_1 = 10   #local variable
#     print(local_var_1)
#     print(global_var)
#
# def func2():
#     local_var_2 = 10   #local variable
#     # print(local_var_1)  #NameError
#     print(local_var_2)
#     print(global_var)
#
# # print(local_var_1)  #NameError
# # print(local_var_2)  #NameError
# func1()
# func2()
#
#
# #Global keyword
# global_var = 20   #global variable
# def func1():
#     # global  local_var_1=10  #SyntaxError: invalid syntax
#     global local_var_1
#     local_var_1 = 10   #local variable
#     print(local_var_1)
#     print(global_var)
#
# def func2():
#     local_var_2 = 10   #local variable
#     print(local_var_1)  #NameError
#     print(local_var_2)
#     print(global_var)
#
# func1()
# print(local_var_1)  #NameError
# func2()
#
# company_name= "Tech Corp"  ##Global variable
# def employee_details():
#     employee_name = "John"  #LOcal variable
#     print(f"Employee: {employee_name}, Company: {company_name}")
#
# def company_info():
#     print(company_name)
#
# employee_details()
# company_info()
