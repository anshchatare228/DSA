# FACTORS OF A NUMBER

# brute force approach
num = 10
result = []
for i in range(1, num//2+1):
    if num % i == 0:
        result.append(i)
        
print(result)

# optimal approach
num = 10
import math
result = []

for i in range(1, int(math.sqrt(num))+1):
    if num % i == 0:
        result.append(i)
        if i != num // i:
            result.append(num // i)
result.sort()
print(result)