# from abc import *
#
#
# class DBInterface(ABC):   #Interface
#     @abstractmethod
#     def connect(self):
#         pass
#     @abstractmethod
#     def disconnect(self):
#         pass
#
# class Oracle(DBInterface):
#     def connect(self):
#         print("Connecting to Oracle Database...")
#     def disconnect(self):
#         print("Disconnecting from Oracle Database...")
#
# class Sybase(DBInterface):
#     def connect(self):
#         print("Connecting to Sybase Database...")
#     def disconnect(self):
#         print("Disconnecting from Sybase Database...")