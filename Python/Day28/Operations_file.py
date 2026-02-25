#write the data (write, append)
#writing data
# f = open("abc.txt","w")
# f.write("This is file handling session in Python")
# f.close()

f = open("abc.txt","w")
f.write("Learning Python is very easy")
f.close()

# Append mode
f = open("abc.txt","a")
f.write("\nJava is difficult than python")
f.close()

# list_lines = ["\nRock\n","Bigshow\n","Kane\n","Randy Orton\n"]
# f = open("abc.txt","a")
# f.writelines(list_lines)
# f.close()

#Reading the data
# f = open("abc.txt","r")
# print(f.read())
# print(f.read(10))
# print(f.readline())
# print(f.readlines())
# print(f.readlines()[2])
# for x in f.readlines():
#     print(x)
# f.close()

#with statement
# with open("abc.txt","a") as f:
#     list_lines = ["Mango\n","Apple\n","Banana\n","Guava\n"]
#     f.writelines(list_lines)
#     print(f.closed)
# print(f.closed)

