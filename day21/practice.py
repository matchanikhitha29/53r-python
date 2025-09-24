# 1. Add all elements of a list
numbers = [5, 10, 15, 20]
print(f"sum is:{sum(numbers)}")


list=[1,2,3,4,5]
print(max(list))
print(min(list))


list=[1,2,3,4,5,6,7,8]
even_count=0
odd_count=0
for i in list:
    if(i%2==0):
        even_count+=1
    else:
        odd_count+=1
print(even_count)
print(odd_count)


list=[1,2,3,4,5,6,7,8]
print(list[::-1])


mylist=[1, 2, 2, 3, 4, 4, 5]
a=list(set(mylist))
print(a)


# sort a list of strings by length
list=["interpret","into","india","indigo","in","i"]
a=sorted(list,key=len)
print(a)


# second largest number in the list
list=[1,2,3,4,5]
max=list[0]
for i in list:
    if i>max:
      max=i
list.remove(max)
i_2=list[0]
for i in list:
    if i>max:
        i_2=i
print(i)


# find sum of all nested list elements
# check if two lists are equal
list1=[1,2,3]
list2=[1,2,3]
if (list1==list2):
    print("two lists are equal")
else:
    print("two lists are not equal")


# merge two lists and sort them
list1=[5,6,7]
list2=[1,2,3]
merged_list=list1+list2
print(sorted(list1+list2))




my_tuple = (1, 2, 3)
my_list = list(my_tuple)
print("List:", my_list)
new_tuple = tuple(my_list)
print("Tuple:", new_tuple)


# check if the tuple contains the value
num=int(input())
tuple=(10,20,30,40)
if num in tuple:
    print("yes")
else:
    print("no")


# unpack a tuple into variables
# Tuple
tuple=(10, 20, 30)
a,b,c=tuple
print(a)
print(b)
print(c)


# count how many times a number appears in list
list= [1, 2, 3, 2, 4, 2, 5]
count = list.count(2)
print(count)


# find index of element in tuple
tuple=(10, 20, 30, 40)
index=tuple.index(30)
print(index)


# slice a tuple from index 1 to 3
tuple=(10,20,30,40)
index=tuple[1:4]
print(index)


# replace element in list with other
list=[1,2,3,4,5]
list[3]=6
print(list)


# filter only strings from mixed lists
list=[1,"list","hello",3,5]
new_list=[]
for i in list:
    if type(i)==str:
     new_list.append(i)
print(new_list)


# take input of the list from the user and print sum
list=[1,2,3,4,5,6,7]
print(sum(list))



























