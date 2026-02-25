# Creation of a string
# s="Saumya"
# s='saumya'
# s="a"
# s='a'
# s=""
# s=''
# s=str(124.23)
# print(type(s))

# Multi line string literals
s="""Learning 
python 
is very easy"""
print(s)

# s = "Learning \"python\" is very easy"   #Error
# s = 'Learning \'python\' is very easy'   #Error
# s = "Learning 'python' is very easy"
# s = 'Learning "python" is very easy'
# s = '''Learning "python" is 'very' easy'''
# s = """Learning "python" is 'very' easy"""
# print(s)

#Access element using index
# s = 'welcome'
# print(s[0])
# print(s[4])
# print(s[-1])
# # print(s[10])  #index error
# print(s[-10])  #index error


#Accssing elements using slice operator
# string[beginindex:endindex:step]
s = "Learning Python is very very easy!!!"
# print(s[1:7:1])
# print(s[1:7])
# print(s[1:7:2])
# print(s[:7])
# print(s[1:])
# print(s[:])
# print(s[::])
# print(s[::1])
# print(s[0:10000:1])
# print(s[-1:-10000:-1])
# print(s[3:7:-1])
# print(s[7:3:1])
# # print(s[0:10:0])
# print(s[0:0:1])
# print(s[0:0:-1])
# print(s[1:1:1])
print(s[2::7])