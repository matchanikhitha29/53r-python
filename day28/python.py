l1="hello"
l2={}
for item in l1:
    if item in l2:
        l2[item]+=1
    else:
        l2[item]=1
print(l2)