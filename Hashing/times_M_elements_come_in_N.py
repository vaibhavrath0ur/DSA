n = [5,3,2,2,1,5,5,7,5,10]
m = [10,111,1,9,5,67,2]

# Brute force

# for num in m :
#     count = 0
#     for x in n:
#         if x == num:
#             count += 1

#     print(num , ":" , count)


# Optimal using list

# Hash_list = [0]*11
# for num in n:
#     Hash_list[num] += 1

# print(Hash_list)

# for num in m:
#     if num<1 or num>10:
#         print(num, ":", 0)
#     else:
#         print(num , ":",Hash_list[num])


# using Dictionary 

hash_map = {}
for num in n:
    hash_map[num] = hash_map.get(num,0)+1

for num in m:
    print(num, ":",hash_map.get(num,0))


