# Reecursion --> function calling itself continously until a certain condition satisfies is known as recursion

# def open_giftbox(n):
#     if n>1:
#         print(f'box{n} is opened')
#         open_giftbox(n-1)
#     else:
#         print("gift found")
# open_giftbox(5)

# def factorial(n):
#     fact=1
#     if n==1 or n==0:
#         return fact
#     else:
#         return n*factorial(n-1)
# print(factorial(5))

# print first 10 fibanocci series by using recurssion
# n=int(input())
# n1=0
# n2=1
# for i in range(n):
#     print(n1,end=" ")
#     n1,n2=n2,n1+n2

# x=[1,2,3,[4,5,6]]
# sum=0
# for val in x:
#     if isinstance(val,list):
#         for i in val:
#             sum+=i
#     else:
#         sum+=val
# print(sum)

x=[1,2,3,[4,5,6]]
def recursive_sum(lst):
    sum=0
    for val in lst:
        if isinstance(val,list):
            sum+=recursive_sum(val)
        else:
            sum+=val
    return sum
print(recursive_sum(x))

