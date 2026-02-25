#Positional Argument
# def book_flight(from_city,to_city,departure_date):
#     print(f"Flight booked from {from_city} to {to_city} on {departure_date}")
#
# book_flight("New York", "London","2025-02-15")
# book_flight("2025-02-15","New York", "London")
# book_flight("New York", "London")  #TypeError

#Keyword Arguments
# def book_flight(from_city,to_city,departure_date):
#     print(f"Flight booked from {from_city} to {to_city} on {departure_date}")
#
# book_flight(from_city="Newyork", to_city="London",departure_date="2025-02-15")
# book_flight(departure_date="2025-02-15", from_city="Newyork", to_city="London")
# book_flight(departure_date="2025-02-15", from_city="Newyork")

# def wish(name,msg):
#     print("Hello", name, msg)
#
# wish("Radha","Good Morning")
# wish("Kailash",msg = "Good morning")
# wish(name = "Ram", "Good morning")  #SyntaxError: positional argument follows keyword argument

#Default Arguments
# def func(i,j=100):
#     print(i/j)
#
# func(10)
# func(10,500)

# def caluclate_price(meal_price,tax_rate=0.08):
#     total_price = meal_price + (meal_price * tax_rate)
#     print(f"Total price: ${total_price:.2f}")
#
# caluclate_price(100)  #$108.00
# caluclate_price(100,0.1)
# caluclate_price(100,tax_rate=0.1)

# def wish(name="Madhan",msg="Good Morning"):
# def wish(name, msg="Good Morning"):
# def wish(name="Madhan",msg):

#Variable length Arguments
# def sum(*n):
#     print(n)
# def sum(*n):
#     total = 0
#     for x in n:
#         total = total+x
#     print(total)
#
#
# sum()
# sum(1)
# sum(1,2)
# sum(1,2,3)

# def order_pizza(size,*toppings):
#     print(f"Ordered a {size} pizza with the following toppings: {', '.join(toppings)}.")
#
# order_pizza("Large","Pepperoni", "Mushrooms", "Olives")
# order_pizza("Medium")

# def f1(*s,n1):
#     for x in s:
#         print(x)
#     print(n1)
#
# f1("A","B",n1=10)

#Keyword Variable Length Argument
# def display(**n):
#     print(n)
#
# display(n1=10,n2=20,n3=30)
# display(n1=100,n2=200,n3=300)

# def create_user_profile(name, age, **additional_info):
#    profile = {
#        "Name": name,
#        "Age": age
#    }
#    profile.update(additional_info)  # Add additional information to the profile
#    print("User Profile:", profile)
#
# create_user_profile("Madhan", 30, location="Chennai", profession="Tester", hobbies="Reading")
# create_user_profile("Radha","65",proffession="Trader")


#All typoes of Arguments
# def func(a, b, c=30, *args, **kwargs):
#    print(f"a: {a}, b: {b}, c: {c}")
#    print(a+b+c+sum(args)+sum(kwargs.values()))
# func(10, 20)    # Positional arguments    #output 60
# func(b=20, a=10)   # Keyword arguments   #output 60
# func(10, 20, c=40)   # Default arguments   #output 70
# func(10, 20, 40, 50, 60)   # Variable-length arguments   #output 180
# func(10, 20, d=50, e=60)   # keyword Variable-length arguments   #output 170
