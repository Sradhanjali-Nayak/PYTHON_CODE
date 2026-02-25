# Creation of list
# list_1 = []  #empty list
# list_1 = [10,10.5,True,"Welcome","c",10+50j]  # element in advance
# list_1 = list(range(11))  # Type Casting
# list_1 = eval(input("Enter List : "))
# s="Learning python is very easy"
# list_1 = s.split()
# print(type(list_1))
# print(list_1)

# Access elements in list
# list_1 = [10,10.5,True,"Welcome","c",10+50j]

# index
# print(list_1[0])
# print(list_1[-5])
# print(list_1[10])  #index error
# print(list_1[-100]) #index error

# Slice operator  ---> list[startindex:endindex:step]
# list_1 = [10,10.5,True,"Welcome","c",10+50j]
# print(list_1[2:10])
# print(list_1[2:10:-1])
# print(list_1[12:10:1])

#List vs mutability
# list_1 = [10,10.5,True,"Welcome","c",10+50j]
# print(list_1)
# print(id(list_1))  #2815876899200  #2931551740288
# # list_1[3] = False
# list_1.append(20000)
# print(list_1)
# print(id(list_1))   #2815876899200  #2931551740288


#Traversing
# list_1 = [10,10.5,True,"Welcome","c",10+50j]
# # while loop forward direction
# i = 0  #start value
# n = len(list_1)   #6
# while i<n:   #condition   #i = 0  1 2......4 5 6
#     print(list_1[i])  #10 10.5 True......c 10+5j
#     i = i+1   #increment  #i= 1  2 .....5 6

#while loop reverse direction
# i = -1  # start value
# n = len(list_1)  # 6
# while i >- n:  # condition
#     print(list_1[i])
#     i = i - 1  #Decrement

#for loop in forward direction
# list_1 = [10,10.5,True,"Welcome","c",10+50j]
# # for x in list_1:
# #     print(x)
# for x in list_1[::]:     #using slice operator
#     print(x)

#for loop in Reverse direction
# list_1 = [10,10.5,True,"Welcome","c",10+50j]
# for x in list_1[::-1]:
#     print(x)

#functions of lists
sample_list = [10, 20, 30, 40, 50, 20]
# print(len(sample_list))  #6
# print(sample_list.count(20))   #2
# print(sample_list.index(20))   #1
# print(sample_list.index(200))  #Value Error
# sample_list.append(2000)
# sample_list.append(20000)
# print(sample_list)
# sample_list.insert(2,2000)
# sample_list.insert(12,2000)
# sample_list.insert(-12,2000)
# sample_list.extend(['a','b','c'])
# sample_list.remove(20)
# sample_list.remove(200)  #ValueError
# print(sample_list.pop(2))
# print(sample_list.pop())
# sample_list.reverse()
# sample_list.sort(reverse=False)
# sample_list.sort(reverse=True)
# sample_list.clear()
# print(sample_list)

#aliasing
# a = [10,20,30,40]
# b = a   #aliasing
# print(a)
# print(b)
# b[2] = 777
# print(a)
# print(b)

#cloning
# a = [10,20,30,40]
# b = a[::]   #Cloning  using slice operator
# print(a)
# print(b)
# b[2] = 777
# print(a)
# print(b)

# a = [10,20,30,40]
# b = a.copy()   #Cloning  using copy()
# print(a)
# print(b)
# b[2] = 777
# print(a)
# print(b)

# mathematical operations on list
# a = [10, 20, 30]
# b = [40, 50, 60]
# print(a+b)
# print(a*3)

#comparing lists
# x = ["Dog", "Cat", "Rat"]
# y = ["Dog", "Cat", "Rat"]
# z = ["DOG", "CAT", "RAT"]
# print(x==y)
# print(x!=y)
# print(x==z)
# x = [50, 20, 30]
# y = [40, 50, 60, 100, 200]
# print(x>y) #True
# print(x>=y) #True
# print(x<y) #False
# print(x<=y) #False

#membership operators
# y = [40, 50, 60, 100, 200]
# print(40 in y)
# print(400 not in y)

# Nested List
# n = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
# n = [10, [40, 50, 60], [70, 80, 90]]
# for list1 in n:
#     print(list1)
    # for x in list1:
    #     print(x)


#list comprehension
# s = [item*item for item in range(1,11)]
# s = [item*item for item in range(1,11) if item%2==0]
# words=["Rock","Kane","Batista","Bigshow"]
# s = [item[0] for item in words]
# print(s)
