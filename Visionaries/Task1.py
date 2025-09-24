# # 1
# prime_list=[]
# prime_sum=0
# for index in range(1,101):
#     fact_count=0
#     for num in range(1,index+1):
#         if(index%num==0):
#             fact_count+=1
#     if(fact_count==2):
#         prime_sum+=index
#         prime_list.append(index)
# print(f"prime_list:{prime_list}")
# print(f"prime_sum:{prime_sum}")
# digit_count=sum([int(x) for x in str(prime_sum)])
# print(f"digit_count:{digit_count}")




# # 2
marks=[[78,98,67,56,35,45],[67,68,78,98,56,99],[98,67,54,37,78,65]]
for sub_index in range(6):
    sub_total=marks[0][sub_index]+marks[1][sub_index]+marks[2][sub_index]
    sub_percentage=sub_total/3
    print(f"subject{sub_index+1}:{sub_percentage:.3f}")
    
total_sum=0
for person_index in range(3):
    person_total=sum(marks[person_index])
    total_sum+=person_total
    person_percentage=person_total/3
    print(f"person {person_index+1}: {person_percentage:.3f}")
    
overall_percentage=total_sum/(3*6)
print(f"overall_percentage:{overall_percentage:.3f}")
standard_percentage=overall_percentage
print(f"standard_percentage:{standard_percentage:.3f}")