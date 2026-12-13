
def func(num, left, right):
    if left >= right:
        return

    num[left],num[right] = num[right],num[left]
    func(num, left+1, right-1)

num = [5,7,3,2,6,1,5,9]
left = 2
right = 5
func(num,left, right)
print(num)