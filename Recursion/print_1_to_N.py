
def func(N):
    if N==0:
        return

    func(N-1)
    print(N)

num = int(input("Enter the number N: "))
print("print number from 1 to N :")
func(num)