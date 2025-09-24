# abcde
# abcd
# abc
# ab
# a
num=5
for i in range(0,num):
    for j in range(0,num-i):
        print(chr(j+97),end=" ")
    print()

# aaaaa
# bbbb
# ccc
# dd
# e
num=5
for i in range(0,num):
    for j in range(0,num-i):
        print(chr(i+97),end=" ")
    print()


# eeeee
# dddd
# ccc
# bb
# a
num=5
for i in range(num-1,-1,-1):
    for j in range(0,i+1):
        print(chr(i+97),end=" ")
    print()