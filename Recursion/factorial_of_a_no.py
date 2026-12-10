def func(N):
    if N==0 or N==1:
        return 1

    return N*func(N-1)

n = int(input("Enter the number N :"))
fact = func(n)
print("Factorial of N :",fact)
