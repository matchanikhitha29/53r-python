import copy

# info={'details':{'name':'harish','age':45}}
# x=copy.copy(info)
# y=copy.copy(info)

# x['details']['name']='naresh'
# print(info)
# print(x)
# print(y)

# info={'details':{'name':'harish','age':45}}
# x=copy.deepcopy(info)
# y=copy.deepcopy(info)

# x['details']['name']='naresh'
# print(info)
# print(x)
# print(y)


#shallow copy --> it will create the copies of objects within same reference
# copy.copy()

# deep copy --> it will create the copies from the objects with new reference
# copy.deepcopy()

# to ee the difference between s_copy and d_copy, we have to use neted objects only

# score_board={'score':{'runs':145,'wickets':4,'overs':4.4}}
# nithish=copy.copy(score_board)
# sravani=copy.copy(score_board)
# sravani['score']['runs']+=6
# print(score_board)
# print(nithish)
# print(sravani)

pubg={'score':{'kills':0,'health':100}}

sharvan=copy.deepcopy(pubg)
thaman=copy.deepcopy(pubg)
varun=copy.deepcopy(pubg)
arun=copy.deepcopy(pubg)

sharvan['score']['kills']+=4
thaman['score']['health']-=25

print(pubg)
print(sharvan)
print(thaman)
print(varun)
print(arun)