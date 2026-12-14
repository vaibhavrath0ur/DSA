def bubble_sort(num):
    n = len(num)
    for i in range(n-2, -1, -1):
        is_swap = False
        for j in range(0, i+1):
            if num[j]>num[j+1]:
                num[j],num[j+1] = num[j+1],num[j]
                is_swap = True

        if is_swap == False:
            return


num = [5,8,1,6,9,2,4]
bubble_sort(num)
print(num)