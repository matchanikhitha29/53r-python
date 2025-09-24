# # for i in range(5):
# #     for j in range(i+1):
# #         print(i,end=" ")
# #     print()


# # for i in range(1,6):
# #     str=0
# #     for j in range(i):
# #         str=str*10+i
# #     print(str)


# for x in range(1,6):
#     for y in range(1,x+1):
#         print(y,end=" ")
#     print()


# for x in range(1,6):
#     str=0
#     for y in range(1,x+1):
#         str=str*10+y
#     print(str)

# for i in range(5):
#     for j in range(i+1):
#         print(chr(i+97),end=" ")
#     print()

# for x in range(97,102):
#     str=""
#     for y in range(97,x+1):
#         str+=chr(x)
#     print(str)

# for i in range(5):
#     for j in range(i+1):
#         print(chr(j+97),end=" ")
#     print()

# for x in range(97,102):
#     str=""
#     for y in range(97,x+1):
#         str+=chr(y)
#     print(str)

str="Something"
# for x in range(len(str)):
#     for y in range(x+1):
#         print(str[y],end=" ")
#     print()

# op=""
# for i in str:
#     op+=i
#     print(op)

# 1
for i in range(1,6):
    for j in range(1,i+1):
        print(j**2,end=" ")
    print()

# 2
for i in range(1,6):
    for j in range(1,i+1):
        print(i**2,end=" ")
    print()

# 3
num=5
for i in range(0,num):
    for j in range(0,num-i):
        print("*",end=" ")
    print()

# 4
num=5
for i in range(0,num):
    print("*"*(num-i))


