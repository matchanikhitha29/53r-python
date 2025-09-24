# # Armstrong Strong (153 → 1³ + 5³ + 3³ = 153)
# num=153
# temp=num
# sum=0
# while temp>0:
#     rem=temp%10
#     sum+=rem**3
#     temp=temp//10
# if(sum==num):
#     print("ArmStrong Number")
# else:
#     print("Not ArmStrong Number")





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
#     print("not neon")

# Sunny number (8 → 8+1 = 9 → √9 = 3)
num=15
next_num=num+1
# temp=int(num**0.5)+1
# result=temp*temp
# if result==next_num:
#     print("Sunny")
# else:
#     print("not a Sunny number")
if(int(next_num**0.5)==(next_num**0.5)):
    print("sunny")
else:
    print("not sunny")

# 2nd max number
list=[10,0,7,9,54]
max1=0
max2=0
for x in list:
    if x>max1:
        max2=max1
        max1=x
    elif x>max2 and x!=max1:
        max2=x
print(max2)


    

