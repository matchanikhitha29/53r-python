# # perfect number
# num=20.25
# result=num**0.5
# if(result==int(num**0.5)):
#     print("perfect")
# else:
#     print("not perfect")

# # or
# # num=16
# # isPerfect=True
# # for x in range(1,num):
# #     if(x**2==num):
# #         isPerfect=True
# #         break
# # if(isPerfect):
# #     print("perfect")
# # else:
# #     print("nor perfect")

# # Sunny number (8 → 8+1 = 9 → √9 = 3)
# num=8
# nxt_num=num+1
# if((nxt_num**0.5)==int(nxt_num**0.5)):
#     print("sunny number")
# else:
#     print("not")

# # or
# # num=15
# # next_num=num+1
# # temp=int(next_num**0.5)
# # result=temp*temp
# # if result==next_num:
# #     print("Sunny")
# # else:
# #     print("not a Sunny number")

# # Neon Number (9-->9^2-->81-->8+1=9)
# num=9
# square=num*num
# sum=0
# while square>0:
#     rem=square%10
#     sum+=rem
#     square=square//10
# if(sum==num):
#     print("neon")
# else:
#     print("not")

# # prime number
# num=7
# count=0
# for x in range(1,num+1):
#     if num<=1:
#         print("please give grater than one ")
#     elif(num%x==0):
#         count+=1
# if(count==2):
#     print("prime")

# # range prime numbers
# num=50
# for i in range(1,num+1):
#     count=0
#     for a in range(1,i+1):
#         if(i%a==0):
#             count+=1
#     if(count==2):
#         print(i, end=" ")

# # Reverse string
# list=["kiran","lilly"]
# for x in list:
#     reverse=""
#     for i in range(len(x)-1,-1,-1):
#         reverse+=x[i]
#     print(reverse)

# problems using comprehension 
# perfect square
op=[x**2 for x in range(1,21)]
print(op)

# neon numbers
def neon(num):
    square=num*num
    sum=0
    while square>0:
        rem=square%10
        sum+=rem
        square=square//10
    if(sum==num):
        return True
    else:
        return False
op=[x for x in range(1,101) if neon(x)]
print(op)

# sunny number
def sunny(num):
    nxt_num=num+1
    if((nxt_num**0.5)==int(nxt_num**0.5)):
        return True
    else:
        return False
op=[x for x in range(1,101) if sunny(x)]
print(op)

# reverse string
def rev(list):
        reverse=""
        for i in range(len(list)-1,-1,-1):
            reverse+=list[i]
        return reverse
a=["kiran","varun"]
op=[rev(x) for x in a]
print(op)



    

