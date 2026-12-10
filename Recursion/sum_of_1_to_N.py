
def func(N):
    if N==1:
        return 1

    return N + func(N-1)

sum = func(10)
print("Sum of 1 to 10 : ", sum)