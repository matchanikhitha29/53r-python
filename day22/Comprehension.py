# # Comprehension: 
# op=[x+2 for x in range(1,10)]
# print(op)

# # create a list of square of numbers from 1-20 using comprehension
# op=[x**2 for x in range(1,21)]
# print(op)

# list=["kiran","harish","pradeep","nandhini"]
# op=[x.upper() for x in list]
# print(op)

# # print squares of numbers from 10-30 only even numbers 
# op=[x**2 for x in range(10,31) if x%2==0]
# print(op)

# # list1=["hie","hello","welcome","something","king"]
# # op=[i.upper() for x in list1  for i in x if i in "aeiou" count+=1 if count%2==0]
# # print(op)

# list1=["hie","hello","welcome","something","king","queen"]
# def vowelcount(ip):
#     count=0
#     for x in ip:
#         if(x in ['a','e','i','o','u']):
#             count+=1
#     if(count%2==0):
#         return True
#     else:
#         return False
# op=[x.upper() for x in list1 if vowelcount(x)]
# print(op)

# num=28
# count=0
# for x in range(1,28):
#     if num%x==0:
#         count+=x
# if count==num:
#     print("perfect")
# else:
#     print("not perfect")


# def perfectnumber(num):
#     count=0
#     for x in range(1,num):
#         if num%x==0:
#             count+=x
#     if count==num:
#         return True
#     else:
#         return False
# op=[x for x in range(1,50) if perfectnumber(x)]
# print(op)

# cretae a list of armstrong numbers from 100-1000
# research on how to generate comprehension
def armstrong(num):
    count=0
    a=num
    sum=0
    n=num
    while n>0:
        count+=1
        n=n//10
    n=num
    while n>0:
        rem=n%10
        sum+=rem**count
        n=n//10
    if(sum==a):
        return True
    else:
        return False
op=[x for x in range(100,1001) if armstrong(x)]
print(op)





