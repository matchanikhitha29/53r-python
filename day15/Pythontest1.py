
# PYTHON TEST

# CHOOSE THE CORRECT ANSWER

# 1. Which of the following is a valid variable name in Python?
# A) 2nd_value
# B) value@name
# C) _user_name
# D) def
# C)

# 2. What is the purpose of the `id()` function in Python?
# A) To identify variable types
# B) To return the address of the object
# C) To display the name of a variable
# D) To create a new ID for a variable
# B) 

# 3. What is the output of `print(2 + 3 * 4)?
# A) 20
# B) 14
# C) 24
# D) 18
# b)


# 4. Which of the following data types is immutable in Python?
# A) list
# B) dict
# C) set
# D) tuple
# D)

# 5. What does this string operation return: `"hello"[1:4]`?
# A) hel
# B) ell
# C) ello
# D) llo
# B)


# GUESS THE OUTPUT OF THE FOLLOWING CODES

# for i in range(5):
#     if i + 1 == 3:
#         break
#     print("i:", i)
#     print("Loop ended")


# t = [[1, 2], 3]
# t[0].append(4)
# print(t)

# s = ""
# for i in range(4):
#     if i % 2 == 0:
#         s += "A"
#     else:
#         s += "B"
# print(s)

# word = "Python3"
# print(word[1:4] + word[-1] + word[:1])

# result = (3 + 4) * 2 ** 2 - 5
# print(result)


# WRITE CODE FOR THE FOLLOWING QUESTIONS


#  1.  Count Even and Odd Numbers in a List 
#       list1=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#       Given a list of integers, count how many are even and how many are odd integers are there     in the list
#  Example:
#  Input: [1, 2, 3, 4, 5]
#  Output: Number of even numbers are: 2
#         Number of odd numbers are : 3
# Evencount=0
# Oddcount=0
# Input=[1, 2, 3, 4, 5]
# for i in Input:
#     if i%2==0:
#         Evencount+=1
#     else:
#         Oddcount+=1
# print(Evencount)
# print(Oddcount)

# 2.  Find the Largest Number in a List Without Using max()
#     Use a `for` loop to find the largest number in a given list.
#     list1=[23, 43, 28, 57, 12, 11]
# list1=[23, 43, 28, 57, 12, 11]
# max=list1[0]
# for i in list1:
#     if(max<i):
#         max=i
# print(max)



# 3. Check if a String is a Palindrome
#      Check if a string is a palindrome (reads the same forwards and backwards).
#       Example:
#       Input: "madam"
#      Output: True
# Input="madam"
# reverse=Input[::-1]
# if(Input==reverse):
#     print(True)
# else:
#     print(False)
    

# 4. Sum of All Digits in a String
#      Extract digits from a string and return their sum.
#       Example:
#      Input: "abc123xyz"
#      Output: 6 (1 + 2 + 3)
# sum=0
# Input="abc123xyz"
# for i in Input:
#     if i.isdigit():
#         sum+=int(i)
# print(sum)


# 5. Remove Duplicates from a List
#     Write a program that removes duplicates from a list while maintaining order.
# Example:
#      Input: [1, 2, 2, 3, 1]
#     Output: [1, 2, 3]
# Input=[1, 2, 2, 3, 1]
# output=set(Input)
# print(list(output))


# Bonus Question: 
# Print Prime Numbers Between 1 and 50
# Write a program using a loop and conditional statements to print all prime numbers from 1 to 50.
# for num in range(2, 51):
#     for i in range(2, int(num**0.5) + 1):
#         if num % i == 0:
#             break
#     else:
#         print(num, end=" ")

# num=int(input())
# if num>1:
#     for i in range(2,num):
#         if num%i==0:
#             print("not a prime")
#             break
#     else:
#         print("prime")






