# encapsulation-->grouping(packing) and security
# ex--> Class, Burger, Capsule
# access modifiers-->
# public-->name
# protected-->_name
# private-->__name
# public access modifier/specifier/public ember-->if we declare an attribute in one class then we can access it anywhere in the program
# only single class(no inheritance):
# ---------------------------------
# 1.public-->we can access without restrictions
# 2.protected-->we are not supposed to access but we can access.
# 3.Private-->we can't access out of the class but we can hack it using name mangling approach
# which is not recommended but we can access private variables using getter and setter methods
# which will define in the same class.

# multiple class with inhertance:
# -------------------------------
# 1.protected()-->we can allowed to acceess the varible with in the classes which were being inherited and allowing inheritance.
# 2.private()-->as same like before in single class.


# class sample:
#     def __init__(self):
#         self._name="harish"
# obj=sample()
# print(obj._name)


# class parent:
#     def __init__(self):
#         self._user="hairsh"
# class child(parent):
#     def __init__(self):
#         super().__init__()
#         print(self._user) #it is allowed

# obj1=child()


# getter and setter methods
# class sample:
#     def __init__(self):
#         self.__name="harish"
#     def getDetails(self):
#         print(self.__name)
# obj=sample()
# obj.getDetails()

# class Demo:
#     def __init__(self):
#         self.__name="nikki"
# obj=Demo()
# print(obj.__dict__)
# obj.name="kiran"
# print(obj.__dict__)

# class Demo:
#     def __init__(self):
#         self.__name="nikhitha"
#     def setDetails(self):
#         self.__name="kiran"
# obj=Demo()
# print(obj.__dict__)
# obj.setDetails()
# print(obj.__dict__)