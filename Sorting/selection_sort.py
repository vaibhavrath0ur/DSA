# sort in Ascending order 

# def selection(num):
#     n = len(num)
#     for i in range(0,n):
#         min_ind = i
#         for j in range(i+1,n):
#             if num[j] < num[min_ind]:
#                 min_ind = j

#         num[i],num[min_ind] = num[min_ind], num[i]


# num = [1,7,8,4,5,6,9,2]
# print("After selection sort")
# selection(num)
# print(num)


# sort in descending order 

def selection(num):
    n = len(num)
    for i in range(0,n):
        max_ind = i
        for j in range(i+1,n):
            if num[j] > num[max_ind]:
                max_ind = j

        num[i],num[max_ind] = num[max_ind], num[i]


num = [1,7,8,4,5,6,9,2]
print("After selection sort")
selection(num)
print(num)