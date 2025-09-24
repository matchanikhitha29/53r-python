# # List :
# # it is a used to store multiple elements in a single variable
# # mutable
# # Allow duplicates
# # can store different data types


# # List Functions:
# # Append():to add am element at the end of the list
# list=[1,2,3,4,6]
# list.append(9)
# print(list)
# # extend():it used to add multiple values to a list
# list.extend([10,2,3])
# print(list)
# # insert():it is used to insert a value at a specific index position
# list.insert(2,4)
# print(list)
# # remove():it is used to remove elements to a list
# list.remove(10)
# print(list)
# # pop():it removes the last element and returns it
# a=list.pop()
# print(list)
# print(a)
# # count():to get the number of occurnaces of an element
# b=list.count(2)
# print(b)
# # clear():it remove all the elements with in the list
# list.clear()
# print(list)

# # Tuples():they are similar to list but immutable and denoted by ()
# tuple=(1,2,3,2,4)
# print(tuple.count(2)) # it returns the number of occurances of an element in a tuple
# print(tuple.index(3)) # it returns the value  


# Packing() and Unpacking()
# packing():Combining multiple values into single value
# data=1,2,3,4,5
# print(data)
# unpacking():accessing each individual element from the collection of data
# To unpack values from a tuple you have to pass equal number of individual variables as a number of values in the tuple
# if you dont know number of values in a tuple we use arbitary variableswhich are denotes by *.
# a,b,c,d,e=data
# print(a,b,c,d,e)
# a,*b,c=data
# print(a)
# print(b)
# print(c)



