# Polymorphism : One task can be done in different behavioural ways.
# or function with same name behaving differently in different classes.

# class dog():
#     def speak(self):
#         return "Woof!!"
# class cat():
#     def speak(self):
#         return "Meow!!"
# class tiger():
#     def speak(self):
#         return "Roars!!"
# def animal_sounds(animals):
#     print(animals.speak())
# Dog=dog()
# Cat=cat()
# Tiger=tiger()
# animal_sounds(Dog)
# animal_sounds(Cat)
# animal_sounds(Tiger)

class SendMsg():
    def send(self,message):
        print(f"msg sent:{message}")
class SendEmail():
    def send(self,message):
        print(f"Email sent:{message}")
class Notifier():
    def send(self,message):
        print(f"Notifier sent:{message}")
def sendMsg(sender,message):
    sender.send(message)
sendMsg(SendMsg(),"Hi your OTP is 1234")
sendMsg(SendEmail(),"Hi your netflix account is about to expired")
sendMsg(Notifier(),"Virus Alert")


