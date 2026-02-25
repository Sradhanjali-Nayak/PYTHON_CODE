#search
# check if an email contains @gmail.com
import re
email = "user123@gmail.com"
pattern = r"@gmail\.com"
match = re.search(pattern,email)
if match:
    print(match.group())
    print(match.start())
else:
    print("Not a Gmail Address")

# Checking if a URL contains "https"
# import re
# url = "Visit our secure site at https://example.com"
# pattern = r"https"
# match = re.search(pattern,url)
# if match:
#     print(match.group())
#     print(match.start())
# else:
#     print("Not a Gmail Address")

# Extracting all email addresses from a document
# import re
# text = "Contact us at support@gmail.com or sales@yahoo.com."
# pattern = r"[a-zA-Z0-9]+@[a-z]+\.com"
# emails = re.findall(pattern,text)
# print(emails)

# Extracting all dates from a text
# import re
# pattern = r"\d{2}/\d{2}/\d{4}"
# text = "The project started on 12/05/2023 and will end by 25/11/2024."
# dates = re.findall(pattern,text)
# print(dates)

# Finding positions of all phone numbers in text
# import re
# text = "My numbers are 9876543210 and 8765432109."
# pattern = r"\d{10}"
# matches = re.finditer(pattern,text)
# for match in matches:
#     print(match.group(),match.start(),match.end())

# Finding all hashtag positions in a social media post
# import re
# pattern = r"#\w+"  # Matches words starting with #
# text = "Loving the #sunset and #beachvibes on this amazing trip! #travel #nature"
# matches = re.finditer(pattern, text)
# for match in matches:
#    print(f"Found '{match.group()}' at index {match.start()} to {match.end()}")

#censoring badwords in an chat application
# import re
# pattern = "badword"
# # text = "you are a badword!"
# clean_text = re.sub(pattern,"****",text)
# print(clean_text)

#Mask Data in a Text
# import re
# pattern = r"\d{4}-\d{4}-\d{4}-\d{4}"
# text = "My cards are 1234-5678-9012-3456 and 9876-5432-1098-7654."
# clean_text = re.sub(pattern,"****_****_****_****",text)
# print(clean_text)

#Mask Data in a Text
# import re
# pattern = r"\d{4}-\d{4}-\d{4}-\d{4}"
# text = "My cards are 1234-5678-9012-3456 and 9876-5432-1098-7654."
# clean_text = re.subn(pattern,"****_****_****_****",text)
# print(clean_text)

#split - split sentence into words
# import re
# pattern= r"\s+"
# text = "Python     is     fun!"
# words = re.split(pattern,text)
# print(words)

#check if a string starts with a specific word
# import re
# pattern = "^Hello"  # Pattern should be at the start
# text1 = "Hello, welcome to Python!"
# text2 = "Welcome, Hello Python!"
# print(bool(re.match(pattern, text1)))  # True (Starts with "Hello")
# print(bool(re.match(pattern, text2)))  # False (Doesn't start with "Hello")

#check a specific string ends with a specif word
# import re
# pattern = "Python!$"  # Pattern should be at the end
# text1 = "Hello, welcome to Python!"
# text2 = "Python is fun"
# print(bool(re.search(pattern, text1)))  # True (Ends with "Python!")
# print(bool(re.search(pattern, text2)))  # False (Doesn't end with "Python!")

# Validating if a string is exactly "Python" (nothing before or after)
# import re
# pattern = r"^Python$"
# print(bool(re.fullmatch(pattern, "Python")))   # True (Exact match)
# print(bool(re.fullmatch(pattern, "Python3")))  # False (Extra characters)
# print(bool(re.fullmatch(pattern, " Learn Python ")))  # False (Whitespace)


#webscrapping
import re,requests

respose = requests.get("https://www.redbus.in/info/contactus")
# print(respose.text)
# pattern = r"[a-zA-Z0-9]+@[a-z]+\.com"
pattern = r"https?://[a-zA-Z0-9./-]+"
print(re.findall(pattern,respose.text))

