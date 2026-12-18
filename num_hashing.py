#BRUTE APPROACH
n = [1,1,2,3,4,5,1,2,7,4,8,1,5,5,8,9,10,1,5,3,4,10,0,2,4,6,7,2,3,6]
m = [1,2,6,4,33,78,4,1,35,8,0,1,12,10,123,54,11,8,45,34,9,0,0,3,12]

count = {}

for i in range(0, int(len(m))):
    num = m[i]

    #agar number 10 se zyada hai to skip, cause n have constraints
    if num > 10 or num in count:
        continue

    freq= 0
    for j in range(0, int(len(n))):
        if num == n[j]:
            freq += 1

    if freq > 0:
        count[num] = freq

print(count)


# #BETTER BRUTE APPRAOCH
n = [1,1,2,3,4,5,1,2,7,4,8,1,5,5,8,9,10,1,5,3,4,10,0,2,4,6,7,2,3,6]
m = [1,2,6,4,33,78,4,1,35,8,0,1,12,10,123,54,11,8,45,34,9,0,0,3,12]

count = {}

for num in m:
    if num in count:
        continue

    freq = 0
    if num <= 10:
        for x in n:
            if num == x:
                freq += 1 

    if freq > 0:
        count[num] = freq

print(count)

#OPTIMAL APPROACH USING HASHING
n = [1,1,2,3,4,5,1,2,7,4,8,1,5,5,8,9,10,1,5,3,4,10,0,2,4,6,7,2,3,6]
m = [1,2,6,4,33,78,4,1,35,8,0,1,12,10,123,54,11,8,45,34,9,0,0,3,12]

hash_list = [0] * 11

for num in n:
    hash_list[num] += 1

count = {}

for num in m:

    if  num > 10 or num in count:
        continue

    else:
        count[num] = hash_list[num]


print(count)

