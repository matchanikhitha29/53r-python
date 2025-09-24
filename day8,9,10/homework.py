# #even or odd
# n=int(input())
# if(n%2==0):
#     print("even")
# else:
#     print("odd")

# #postive,negative,and zero
# n=int(input())
# if(n>0):
#     print("positive")
# elif(n<0):
#     print("nagative")
# else:
#     print("Zero")


# Age group clasifier
# age=int(input())
# if(age>0 and age<=12):
#     print("kids")
# elif(age<=19):
#     print("teenage")
# elif(age<=40):
#     print("Young")
# elif(age<=59):
#     print("Young")
# else:
#     print("Senoir citizen")

# # Grade Evaluator
# Telugu=int(input())
# Hindi=int(input())
# English=int(input())
# Maths=int(input())
# Science=int(input())
# Social=int(input())
# Average=(Telugu+Hindi+English+Maths+Science+Social)/6
# if(Average>=90):
#     print("A")
# elif(Average>=80):
#     print("B")
# elif(Average>=70):
#     print("C")
# elif(Average>=60):
#     print("D")
# else:
#     print("FAIL")

# Triangle Type Check
# a=int(input())
# b=int(input())
# c=int(input())
# if(a+b>c and b+c>a and c+a>b):
#     if(a==b==c):
#         print("EQUALATERAL")
#     elif(a==b or b==c or a==c):
#         print("ISOSCELES")
#     else:
#         print("SCALEN")
# else:
#     print("give the correct values")

# ATM 
# Balance=int(input())
# Withdrawl_Amount=int(input())
# if(Withdrawl_Amount<=Balance):
#     if(Withdrawl_Amount%100==0):
#         print("Sufficient balance")
#     else:
#         print("enter 100 multiples")
# else:
#     print("Insufficient balance")



# def study(name="student",Programme="engineering"):
#     print(f"welcome {name},Hope you do good in your {Programme}, program")
# study("Kiran","Mechanical")
# study()

# def function(name,age):
#     future_age=age+10
#     print(f"{name} will be {future_age} after 10 years")
# function("Arjun",20)


def display_student_details(**kwargs):
    print("Student Details:")
    print(f"Name        : {kwargs.get('name')}")
    print(f"Age         : {kwargs.get('age')}")
    print(f"Phone Number: {kwargs.get('phone')}")
    print(f"Address     : {kwargs.get('address')}")
    print(f"Email       : {kwargs.get('email')}")
    print(f"Blood Group : {kwargs.get('blood_group')}")
display_student_details(
    email="nikhitha@example.com",
    name="Nikhitha",
    age=22,
    blood_group="B+",
    phone="9876543210",
    address="Vizag"
)







