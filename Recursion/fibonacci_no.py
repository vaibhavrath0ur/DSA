
def func(num):
    if num == 0 or num == 1:
        return num
    return func(num-1) + func(num-2)

terms = 10

if terms <=0:
    print("please enter a positive integer.")

else:
    print("fibonacci sequence")
    for i in range(terms):
        print(func(i), end=" ")