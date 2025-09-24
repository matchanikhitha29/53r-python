'''
# string:sequence of characters with enclosed quotations
str="python"
print(len(str))
newstr=str.upper()
lowerstr=str.lower()
print(newstr)
print(lowerstr)

# strip():removes white spaces from both ends.
str1=" Hello Python "
print(str1.strip())

# lstrip():remove spaces from the left side of the string
print(str1.lstrip())

# rstrip():remove spaces from the right side of the string
print(str1.rstrip())

# replace():
str3="I Like Java"
print(str3.replace('Java','Python'))'''

# join():it combines sequence of words into a single string
list1=["I","Like","Cooking"]
print(" ".join(list1))

