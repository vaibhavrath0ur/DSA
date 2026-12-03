# Brute force method

# n = 36
# factors = []
# for i in range(1, n+1):
#     if n%i==0:
#         factors.append(i)

# print("Factors of n are :", factors)


# Better solution

# n = 36
# factors = []

# for i in range(1, n//2+1):
#     if n%i==0:
#         factors.append(i)

# factors.append(n)
# print("factors of n are :", factors)


# Optimal solution

import math

n = 36
factors = []

for i in range(1,(int)(math.sqrt(n)+1)):
    if n%i==0:
        factors.append(i)
        if n//i != i:
            
            factors.append(n//i)

factors.sort()
print("factors are :",factors)