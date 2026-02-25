#file existence checking
# import os
# import pathlib
# location = "abc.txt"
# print(os.path.isfile(location))
# print(os.path.exists(location))
# print(pathlib.Path(location).exists())

# seek and tell methods
# f = open("abc.txt","r")
# print(f.tell())
# print(f.read(2))
# print(f.tell())
# f.seek(0)
# print(f.tell())
# f.close()

#Binary file handling
# f1 = open("MainBefore.jpg","rb")
# f2 = open("MainBefore2.jpg","wb")
# print(f1.read())
# print(f1.tell())
# print(f1.read())
# bytes = f1.read()
# f2.write(bytes)
# f1.close()
# f2.close()

#Zipping and Unzipping
# from zipfile import ZipFile,ZIP_DEFLATED
# Zipping
# with ZipFile("Compressed.zip","w",compression=ZIP_DEFLATED) as f:
#     f.write("abc.txt")
# Unzipping
# with ZipFile("Compressed.zip","r") as f:
#     print(f.namelist())
#     f.extractall("Unzipped_data")

#working with directories
import os
print(os.getcwd())
print(os.path.dirname(os.getcwd()))
os.mkdir("sub_directory/sub_directory")
os.makedirs("sub_directory/sub_directory")
os.rmdir("sub_directory/sub_directory")
# os.removedirs("sub_directory/sub_directory")
# print(os.listdir("."))
# for x  in os.walk("."):
#     print(x)

#information about file
# import os
# import time
#
# stats = os.stat("abc.txt")
# print(stats.st_size)
# print(time.ctime(stats.st_mtime))
# print(time.ctime(stats.st_atime))
# print(time.ctime(stats.st_ctime))


#pickling and Unpickling
import pickle
# data = {
#    "name": "Alice",
#    "age": 30,
#    "city": "New York"
# }

# with open("data.pkl", "wb") as f:
#    pickle.dump(data, f)
# print("Data has been pickled and saved to 'data.pkl'.")
#
#
# with open("data.pkl", "rb") as f:
#    loaded_data = pickle.load(f)
# print("Data has been unpickled:", loaded_data)









