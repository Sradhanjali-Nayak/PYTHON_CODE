#if
# x = 3
# if x>5:print("x is greater than 5")


#if-else
# y = 330
#
# if y%2 == 0:
#     print("y is an even number")
# else:
#     print("y is odd number")

# name = input("Enter Name = ")
# if name == "sunod":
#     print("Hello Sunod Good Morning")
# else :
#     print("Hello Guest How are you ?")

#if - elif - else
# name = input("Enter Name = ")
# if name == "sunod":
#     print("Hello Sunod Good Morning")
# elif name == "vihari":
#     print("Hello Vihari Good Morning")
# elif name == "anshu":
#     print("Hello Anshu Good Morning")
# else :
#     print("Hello Guest How are you ?")

# marks = 65
#
# if marks >= 90:
#     print("A Grade")
#
# elif marks >= 80:
#     print("B Grade")
#
# elif marks >= 70:
#     print("C Grade")
#
# else:
#     print("He is Success")


# brand = input("Enter your favourite brand = ")
#
# if brand == "RC":
#     print("it's a children's brand")
# elif brand == 'KF':
#     print("It is not that much kick")
# elif brand == "FO":
#     print("Buy one get one free")
# else:
#     print("Other Brands are not recomended")

#Nested if - else
y = int(input("Enter some number = "))

if y > 0:
    if y%2 == 0:
        print("It is an Positive and Even Number")
    else:
        print("It is an Positive and Odd Number")

elif y<0:
    print("It is an Negative Number")

else:
    print("It is Zero")
