# two types of errors: 
# 1. compile time error
# 2. run time error

# errors which occur during compliation due to syntax errors mainly can be considered as compile time errors
# errors which occurs during runtime/execution time due to inputs from the user can be considered as runtime errorss

# compile time errors we need to resolve by writing cide without any syntax mistakes
# runtime errors we have to handle by using some techniques like exception handling 
# try and except blocks 



# try:
#     x=int(input("enter x value:"))    
#     y=int(input("enter y value:")) 
#     print(x/y)
# except TypeError as error:
#     print("division can be done only b/wn numbers",error)
# except ZeroDivisionError as error:
#     print("we cant divide any number with 0",error)
# except ValueError as error:
#     print("input should be integer",error)
# except NameError as error:
#     print("variable not defined")
# except:
#     print("something went wrong")    
# finally:
#     print("code executed suceesfully")      

# IndexError      
# AttributeError  
# KeyError


# try:
#     open("./nikhitha.txt","r")
# except FileNotFoundError:
#     print("file not found")


# try:
#     import some
# except ModuleNotFoundError:
#     print("module not found")

