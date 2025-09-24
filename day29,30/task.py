# def is_prime(end_range):
#     sum=0
#     starting_range=10
#     for i in range(starting_range,end_range+1):
#         count=0
#         for j in range(1,i+1):
#             if i%j==0:
#                 count+=1
#         if count==2:
#             sum+=1
#     print(sum)
# is_prime(50)

# n1="111"
# n2="100"
# sum1=0
# sum2=0
# k=0
# l=0
# for i in range(len(n1)-1,-1,-1):
#     op1=int(n1[i])*(2**k)
#     sum1+=op1
#     k+=1
# for j in range(len(n2)-1,-1,-1):
#     op2=int(n2[j])*(2**l)
#     sum2+=op2
#     l+=1
# print(str(bin(sum1+sum2))[2:])


# s=input()
# res=s[0]
# c=1
# for i in range(1,len(s)):
#     if s[i]==s[i-1]:
#         c+=1
#         if c<3:
#             res+=s[i]
#     else:
#         c==1
#         res+=s[i]
# print(res)
        

# amount=21
# total_choco=amount
# wrapers=amount
# while wrapers>=3:
#     extra=wrapers//3
#     total_choco+=extra
#     wrapers=extra+extra%3
# print(total_choco)
   

