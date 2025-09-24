# Terinary
# is_login=True
# print("Welcome to dashboard") if is_login else print("please login")

# a=3
# b=4
# op=a if a>b else b
# print(op)

# lambda
# op=lambda:"hello"
# print(op())
# # or
# op=lambda:print("hello")
# op()
# # with arguments
# op=lambda x:x+2
# print(op(4))
# # More arguments
# op=lambda x,y:x+y
# print(op(4,5))
# # Lambda with terinary
# op=lambda x:"even" if x%2==0 else "odd"
# print(op(7))

# global Scope
# x=10
# def fun():
#     print(x)
# fun()
# # local Scope
# def sample1():
#     x=5
#     print("hello")
# sample1()

# def fun():
#     global x
#     x=10
# fun()
# print(x)

# x=5
# def sample():
#     global x
#     x=10
# sample()
# print(x)

# global is a scope modifierto cahnge the scope tp global
# nonlocal is used to change scope from enclosed to local but not global

# x="hello"
# def fun1():
#     x=5
#     def fun2():
#         nonlocal x
#         x=10
#     fun2()
#     print(x)
# fun1()
# print(x)


    

