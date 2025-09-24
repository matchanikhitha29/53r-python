
# 1. Problems on int()
print(int(4.89))  # Convert float to int
print(int("7") * 5)  # Convert string to int and multiply

# 2. Problems on float()
num = 10
print(float(num))  # Convert int to float
print(float("3.1415") + 1)  # Convert string to float and add 1

# 3. Problems on complex()
real = 2
imag = 3
c = complex(real, imag)
print(c)  # Create complex number
print(c ** 2)  # Square of complex number

# 4. Problems on round()
print(round(6.72849, 2))  # Round to 2 decimal places

x = float(input())
print(round(x))  # Round user input

# 5. Problems on min() and max()
lst = [2, 5, 1, 9, -3, 6]
print(min(lst), max(lst))  # Min and Max of list

print(max(10, 22, 13))  # Max of 3 numbers

names = ["Zara", "Bob", "Alice"]
print("Alphabetically first:", min(names))  # Alphabetically first

# 6. Problems on pow()
print(pow(2, 5))  

x = int(input("Base: "))
y = int(input("Exponent: "))
print("Result:", pow(x, y))  # User input base and exponent

print(pow(2, 3, 5))  # (2**3) % 5

# 7. Problems on divmod()
print(divmod(23, 5))  # Quotient and remainder

def get_quotient_remainder(a, b):
    return divmod(a, b)
print(get_quotient_remainder(17, 4))

# Convert number to binary using divmod
num = 10
binary = ""
while num > 0:
    num, rem = divmod(num, 2)
    binary = str(rem) + binary
print(binary)

# 8. Problems on abs()
n = int(input())
print(abs(n))

a, b = 10, 25
print(abs(a - b))  # Absolute difference

x, y = 3, -4
print(abs(x) + abs(y))  # Manhattan distance

# Bonus Practice
a = "6"
b = "7"
print(int(a) * int(b))  # Multiply two string inputs


print(round(pow(5, 3) / 7, 3))  # Round to 3 decimal places


nums = [-2, -8, 3, 7]
print(max(nums, key=abs))  # Largest absolute value


f = float(input())
print(pow(2, f))  # 2 raised to user input exponent
