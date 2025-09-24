# # class SampleClass:
# #     -------
# #     -------
# #     -------

# class person:
#     name="kiran"
#     age=25
#     gender="male"
# obj1=person()
# obj2=person()
# print(obj1)
# print(obj2)
# print(obj1.name)
# print(obj2.name)

# # updating value in obj1
# obj1.name="nikhitha"
# print(obj1.name) # reflected in obj1
# print(obj2.name) # doesn't reflected in obj2

# print(person().name) # doesn't reflected to person class also.


# class person:
#     def __init__(self,name,gender,age):
#         self.name=name
#         self.gender=gender
#         self.age=age
# obj_rakesh=person("rakesh","male",25)
# obj_kiran=person("kiran","male",24)
# print(obj_kiran.name)
# print(obj_rakesh.name)

# class app():
#     def __init__(self,name,color,purpose):
#         self.name=name
#         self.color=color
#         self.purpose=purpose
#     def usage(self,appname,category):
#         print(f"{appname} is used for {category}")
# instagram=app("instagram","MultiRedShades","watchingreels")
# facebook=app("Facebook","Blue","News")
# youtube=app("youtube","Red","Entertainment")
# # print(instagram.color,instagram.name,instagram.purpose)

# instagram.usage("instagram","entertainment")
# facebook.usage("facebook","entertainment")
# youtube.usage("youtube","entertainment")


# class BankAccount:
#     def __init__(self,name,email,ph,balance):
#         self.name=name
#         self.email=email
#         self.ph=ph
#         self.balance=balance
#     def deposit(self,d_amount):
#         self.balance=d_amount
#     def withdrawl(self,w_amount):
#         self.balance=w_amount
#     def checkBalance(self):
#         print(self.balance)
# harishAccount=BankAccount("harish","hairsh@email.com",9090879876,15000)
# harishAccount.checkBalance()
# harishAccount.withdrawl(2000)
# harishAccount.checkBalance()

class Dog:
    def __init__(self,name,breed):
        self.name=name
        self.breed=breed
    def bark(self):
        print(f"{self.name} is barking")
max=Dog("max","german shephard")
max.bark()
julee=Dog("julee","golden Restriver")
julee.bark()
puppy=Dog("puppy","shih Tzu")
puppy.bark()





