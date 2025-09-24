# num=5
# for i in range(1,num+1):
#     for j in range(1,i+1):
#         print("*",end=" ")
#     print()

# num=5
# for i in range(0,num):
#     for j in range(0,num):
#         print("*",end=" ")
#     print()

# num=5
# for i in range(1,num+1):
#     for j in range(0,num+1-i):
#         print("*",end=" ")
#     print()

# num=5
# for i in range(1,num+1):
#     print(" "*(i-1)+"*"*(num+1-i))

# num=5
# for i in range(1,num+1):
#     print(" "*(num-i)+"*"*(i))

# num=5
# for i in range(1,num+1):
#     print(" "*(num-i)+"*"*(2*i-1))

# num=3
# for i in range(1,num+1):
#     print(" "*(num-i)+"*"*(2*i-1))
# for j in range(num-1,-1,-1):
#     print(" "*(num-j)+"*"*(2*j-1))

# n=5
# num=1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num,end=" ")
#         num+=1
#     print()

# num=5
# for i in range(1,num+1):
#     print(" "*(num-i),end="")
#     for j in range(1,i+1):
#         print(j,end="")
#     for j in range(i-1,0,-1):
#         print(j,end="")
#     print()

# num=5
# for i in range(1,num+1):
#     print(" "*(num-i),end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     for j in range(i-1,0,-1):
#         print(j,end=" ")
#     print()

# from math import comb
# num=5
# for i in range(num):
#     print(" "*(num-i),end=" ")
#     for j in range(i+1):
#         print(comb(i,j),end=" ")
#     print()

# i=int(input())
# j=int(input())
# print(comb(i,j))

# num=4
# for i in range(1,num+1):
#     print("*"*i+" "*(2*(num-i))+"*"*i)
# for j in range(num,0,-1):
#     print("*"*j+" "*(2*(num-j))+"*"*j)


# num=5
# for i in range(1,num+1):
#     print(" "*(num-i)+"*"*(2*i-1))

# num=5
# for i in range(1,num+1):
#     for j in range(1,num-i+1):
#         print(" ",end=" ")
#     for j in range(1,i+1):
#         if(i==num or j==1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     for j in range(1,i):
#         if(i==num or j==i-1):
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# num=5
# for i in range(1,num+1):
#     print(" "*(i-1)+"*"*(num-i+1))


# num=5
# for i in range(1,num+1):
#     print(" "*(num-i)+"*"*(2*i-1))

# n=5
# num=1
# for i in range(1,n+1):
#     for j in range(1,i+1):
#         print(num,end=" ")
#         num+=1
#     print()


num=5
for i in range(1,num+1):
    for j in range(1,i+1):
        print("*",end=" ")
    print()

n=5
num=1
for i in range(1,n+1):
    for j in range(1,i+1):
        print(num,end=" ")
        num+=1
    print()



num=5
for i in range(1,num):
    print(" "*(num-i)+"*"*i)
for i in range(num,-1,-1):
    if(i==num):
        print("@"*i)
        break
    print()

rows=3
cols=4
for i in range(rows):
    for j in range(cols):
        if(i==0 or i==2):
            print("*",end="")
        elif(i==1):
            if(j==0 or j==cols-1):
                print("*",end="")
            else:
                print(" ",end="")
    print()

num=3
for i in range(1,num+1):
    for j in range(num-i):
        print("  ",end="")
    for k in range(i):
        print("*",end="   ")
    print()






     


