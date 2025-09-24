# def fibnocci(n):
#     if n<=1:
#         return n
#     else:
#         return fibnocci(n-1)+fibnocci(n-2)
# for i in range(7):
#     print(fibnocci(i),end=" ")

# s1="Hello"
# s2="Hello"
# if sorted(s1)==sorted(s2):
#     print("anagram")
# else:
#     print("not")

# num=10
# count=0
# for i in range(1,num+1):
#     if num%i==0:
#         count+=1
# if count==2:
#     print("prime")
# else:
#     print("not a prime")

# num=100
# for i in range(1,num+1):
#     count=0
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1
#     if count==2:
#         print(i,end=" ")
        
# num=100
# sum=0
# for i in range(1,num+1):
#     count=0
#     for j in range(1,i+1):
#         if i%j==0:
#             count+=1
#     if count==2:
#         sum+=1
#         if sum==10:
#             print(i)
#             break

# n=12
# bin=''
# while n>0:
#     r=n%2
#     n=n//2
#     bin=str(r)+bin
# print(bin)

# binary='1010'
# decimal=0
# power=0
# for digit in binary[::-1]:
#     if digit=='1':
#         decimal+=2**power
#     power+=1
# print(decimal)
    
    
    