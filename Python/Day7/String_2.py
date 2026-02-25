# #mathematical operations
# s1 = "Welcome"
# s2 = " to Python Programming"
# s3 = s1+s2
# s3 = s1+2
# print(s3)
# s4 = s1*10
# s4 = s1*s2
# print(s4)

#len
# print(len(s2))
# print(len(s1))

# membership operators  --> Boolean value
# print("a" in s2)
# print("a" not in s2)
# print("Python" in s2)
# print("Java" in s2)
# print("Java" not in s2)

# Remove spaces in string
# s = " Hello "
# print(s.rstrip())
# print(s.lstrip())
# print(s.strip())

#Comparision of Strings
# print(ord("J"))
# print(ord("*"))
# print(ord("~"))
# print(chr(126))
# print(chr(42))
# print(chr(61))
# s1 = 'Brahmani'
# s2 = "Biswaranjan"
# print(s1<s2)
# # print(ord('r'))  #114
# # print(ord('i'))  #105
# print(s1>s2)
# print(s1==s2)


#find substrings
# s = "Python is very very simple very"
# print(s.find("very"))
# print(s.rfind("very"))
# print(s.index("very"))
# print(s.rindex("very"))
# print(s.index("java"))
# print(s.rindex("java"))
# print(s.find("java"))
# print(s.rfind("java"))
# print(s.find("very",18,20))
# print(s.count("very"))
# print(s.count("java"))

#Replace substring
# s = 'Learning Python is very difficult'
# s.replace('difficult',"easy")  #changing data in s
# print(s)
# s1 = s.replace('difficult',"easy")
# print(s1)   #modified string
# print(s)  #original string

#Splitting and Joining
# s = "05-03-2025"
# print(s.split("-"))
# s = "Learning Python is very"
# l = s.split("-")
# # l = s.split()
# print(l)

# # l = ['hyderabad', 'singapore', 'london', 'dubai']
# l = ['05', '03', '2025']
# # s = "-".join(l)
# # s = "/".join(l)
# s = " ".join(l)
# print(s)

#Changing the case
# s = 'learning Python is very Easy'
# print(s.upper())
# print(s.lower())
# print(s.swapcase())
# print(s.title())
# print(s.capitalize())

#Check Type of Characters
# print('priya786'.isalnum())  # True
# print('priya786'.isalpha())  # False
# print('priya'.isalpha())     # True
# print('priya'.isdigit())     # False
# print('786786'.isdigit())    # True
# print('abc'.islower())       # True
# print('Abc'.islower())       # False
# print('abc123'.islower())    # True
# print('ABC'.isupper())       # True
# print('Learning python is Easy'.istitle())  # False
# print('Learning Python Is Easy'.istitle())  # True
# print(' '.isspace())         # True


#String Formatting
# name = "Mohan"
# salary = 25000
# location = "London"

# print("My name is Mohan, Salary is 25000 located in London")
# print(f"My name is {name}, Salary is {salary} located in {location}")
# print("My name is {}, Salary is {} located in {}".format(name,salary,location))
# print("My name is {0}, Salary is {1} located in {2}".format(name,salary,location))
# print("My name is {x}, Salary is {y} located in {z}".format(x=name,y=salary,z=location))
# print("My name is {x}, Salary is {y} located in {z}".format(z=location,x=name,y=salary))


# s2 = "Python is very easy"
# print(s2)
# s3 = s2.replace('easy',"difficult")
# print(s3)
# print(s2)

# a = 10
# a = 20

# test="hello world hello"
# print(test.find('o',0,7))
# print(test.rfind('o',7,15))

s="abcabcaabcabbadda"
print(s.count('a'))
print(s.count('ab'))
print(s.count('a',3,7))

s="john software solutions"
l=s.split()
for x in l:
    print(x)
