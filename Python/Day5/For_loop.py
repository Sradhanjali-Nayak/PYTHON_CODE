#for loop
# print numbers from 1 to 10
# for x in range(1,11,1):
#     print(x)

# print numbers from 10 to 1
# for x in range(10,0,-1):
#     print(x)

#apply on list
# x = ["a",1,10.2,True,False]
#
# for y in x:
#     print(y)

#Apply on String
# s = "Sunny Leone"
# for x in s:
#     print(x)

#generate even and odd numbers
# for x in range(0,101,2):
#     print(x)

# for x in range(1,101,2):
#     print(x)

# print *'s in the left angled triangle form
# n = int(input("Enter number of rows = "))
# for i in range(1,n+1):  #outer for loop --> rows
#     for j in range(1,i+1):    #inner for loop --> cols
#         print('*',end=" ")
#     print()  #move to next line after each row


# Take number of rows as input
n = int(input("Enter number of rows = "))

# Outer loop for rows
for i in range(1, n + 1):
    # Print spaces first
    for j in range(n - i):
        print(" ", end=" ")

    # Print stars
    for k in range(i):
        print("*", end=" ")

    # Move to next line
    print()









