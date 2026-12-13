
# def palindrome(str):

#     l = 0
#     r = len(str) -1
#     while(l < r):
#         if str[l] != str[r]:
#             return False

#         l += 1
#         r =- 1

#     return True

# str = "nitin"
# ispalindrome = palindrome(str)
# if(ispalindrome):
#     print("palindrome")
# else:
#     print("not palindrome")


def func(str, l , r):
    if l > r:
        return True

    if str[l] !=str[r]:
        return False

    return func(str,l+1, r-1)

str = "nitin"
ispalindrome = func(str, 0, len(str)-1)
if(ispalindrome):
    print("is palindrome")
else:
    print("n0t a palindrome")