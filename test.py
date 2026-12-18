n = [1,1,2,3,4,5,1,2,7,1,4,8,1,5,5,8,9,10,1,5,3,4,2,2,10,0,2,4,6,7,2,3,6]
m = [1,2,6,4,33,78,4,1,35,8,0,1,12,10,123,54,11,8,45,34,9,0,0,3,12]

hash_list = [0]*11
count = {}

for num in n:
    hash_list[num] += 1

for num in m:
    if num > 10 or num in count:
        continue

    count[num] = hash_list[num]

print(count)