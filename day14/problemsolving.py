# what is problem solving?
# it is a process of 
# identify the problem.
# Desiging the logical solution.
# Implementing the solution using programming.

# steps to solve a problem:
# understand the problem clearly.
# Breaking the problem into smaller problems.
# Designing the solution for each smaller problem.
# Writing the code for each smaller problem.
# Checking the code for errors.

# Importance of problem solving:
# Problem solving helips to write efficient and optimized codes.
# It nuilds your logical and analytical thinking.
# Helps in understanding and solving real-world problem.
# Helps in coding interviews.

# Problem solving using FOR loop with conditional statement:
# It is a flow control statementused to iterate over a sequence.The sequence could be a list,tuple,string,range etc..
# for i in range(5):
#     print(i)
# Conditional Statements:Conditional statements lets the program to make decision based on a certain condition.
# x=10
# if x>5:
#     print("x is greater")
# else:
#     print("x is lesser")

# print even numbers in the range(1,20)
# for i in range(1,21):
#     if(i%2==0):
#         print(i,end=" ")
# print odd numbers from (1,100)
# for i in range(1,101):
#     if(i%2!=0):
#         print(i, end=" ")

# print numbeers which are divisible by 5(1,50)
# for i in range(1,51):
#     if(i%5==0):
#         print(i, end=" ")

# print multiples of 3, multiples of 5 and multiples of both 3 and 5.
# for i in range(1,51):
#     if(i%3==0 and i%5==0):
#         print(f"{i} multiple of both 3 and 5")
#     elif(i%3==0):
#         print(f"{i} is multiple of 3")
#     elif(i%5==0):
#         print(f"{i} is multiple of 5")
#     else:
#         print(f"{i} not multiple of 3 and 5")

# finf the n number of numbers divisible by both 3 and 7(1,100)
# count=0
# for i in range(1,101):
#     if(i%3==0 and i%7==0):
#         count+=1
# print(count)

# print all uppercase adn lowercase alphabets in a string also give the count of each type.
# UPPERcount=0
# LOWERcount=0
# x="TArunsatHISHsneHA"
# for i in x:
#     if i.isupper():
#         UPPERcount+=1
#     else:
#         LOWERcount+=1
# print(UPPERcount)
# print(LOWERcount)

# Return all the perfect square from 1 to 100
# for i in range(1,101):
#     if(i**0.5==int(i**0.5)):
#          print(f"{i} perfect square")
#     else:
#         print(f"{i} not perfect square")

# 1. Check Even or Odd
num = int(input("Enter a number to check even or odd: "))
if num % 2 == 0:
    print("Even")
else:
    print("Odd")

# 2. Age Group Classifier
age = int(input("Enter your age: "))
if age < 13:
    print("Child")
elif 13 <= age < 20:
    print("Teen")
else:
    print("Adult")

# 3. Check if a given number is positive, negative, or zero
number = float(input("Enter a number to check if it's positive, negative, or zero: "))
if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")

# 4. Divisibility Checker
div_num = int(input("Enter a number to check if it's divisible by both 3 and 5: "))
if div_num % 3 == 0 and div_num % 5 == 0:
    print("Divisible by both 3 and 5")
else:
    print("Not divisible by both 3 and 5")

# 5. Find Largest of Two Numbers
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
if a > b:
    print("Larger number is:", a)
elif b > a:
    print("Larger number is:", b)
else:
    print("Both numbers are equal")

# 6. Triangle Validity Checker
s1 = float(input("Enter side 1: "))
s2 = float(input("Enter side 2: "))
s3 = float(input("Enter side 3: "))
if (s1 + s2 > s3) and (s2 + s3 > s1) and (s1 + s3 > s2):
    print("These sides can form a triangle")
else:
    print("These sides cannot form a triangle")

# For loop with sequential data:
# 1. Print each character of a string
text = "hello"
for char in text:
    print(char, end=" ")
print()  # for newline

# 2. Sum of first 10 natural numbers
sum= 0
for i in range(1, 11):
    sum += i
print("Sum of first 10 natural numbers:", sum)

# 3. Print even numbers from 1 to 20
for i in range(2, 21, 2):
    print(i, end=" ")
print()

# 4. Print elements in a list
items = ["pen", "pencil", "eraser"]
for item in items:
    print(item)

# 5. Print common elements in two lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
for i in list1:
    if i in list2:
        print("Common element:", i)

# 6. Print all elements in a set
my_set = {"apple", "banana", "cherry"}
for item in my_set:
    print(item)

# 7. Count how many items are in a set using a loop
colors = {"red", "blue", "green", "yellow"}
count = 0
for color in colors:
    count += 1
print("Number of items in set:", count)

# 8. Print all keys and values in a dictionary
person = {"name": "Alice", "age": 25, "city": "Delhi"}
for key in person:
    print(key, ":", person[key])

# 9. Count how many values in a dictionary are greater than 50
scores = {"math": 45, "english": 55, "science": 80, "history": 40}
count = 0
for value in scores.values():
    if value > 50:
        count += 1
print("Values greater than 50:", count)

# 10. Create a new dictionary with only items where the value is even
data = {"a": 1, "b": 4, "c": 6, "d": 3}
new_data = {}
for key in data:
    if data[key] % 2 == 0:
        new_data[key] = data[key]
print("New dictionary with even values:", new_data)

