# *
# **
# ***
# ****
# *****
num=5
for i in range(0,num):
    for j in range(0,i+1):
        print("*",end="")
    print()

# 1
# 22
# 333
# 4444
# 55555
for i in range(1,num+1):
    for j in range(1,i+1):
        print(i,end="")
    print()

# harish
# h
# ha
# har
# hari
# haris
# harish
str="harish"
for i in range(0,len(str)):
    for j in range(0,i+1):
        print(str[j],end="")
    print()

# a
# bb
# ccc
# dddd
# eeeee
for i in range(1,num+1):
    for j in range(1,i+1):
        print(chr(i+96),end="")
    print()

# a
# ab
# abc
# abcd
# abcde
for i in range(1,num+1):
    for j in range(1,i+1):
        print(chr(j+96),end="")
    print()



