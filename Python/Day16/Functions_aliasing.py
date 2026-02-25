# Function aliasing
# import requests
# base_url = "https://jsonplaceholder.typicode.com"
# get = requests.get
# post = requests.post
# del requests.get
# response = get(f"{base_url}/users/1")
# new_post = post(f"{base_url}/posts", json={"title": "Hello", "body": "World", "userId": 1})
# print(new_post.json())
# print(response.json())

# def greet():
#     print("Hello")
#
# wish = greet   #function aliasing
# greet()   #function call
# wish()
# del greet
# wish()
# greet()

# import logging
# crt_msg = logging.warn
# crt_msg("This is a critical message")



#Nested functions
# def outer():
#     print("Outer function satrted...")
#     def inner():
#         print("Inner function Execution satrted...")
#     print("Outer function calling inner function")
#     # inner()
#     return inner
#
# # inner()
# f = outer()
# f()
# f()
# f()

def perform_transaction():
    def verify_acount():
        print("Verifying Account")
    def log_transaction():
        print("Transaction Logged")
    verify_acount()
    log_transaction()

perform_transaction()
