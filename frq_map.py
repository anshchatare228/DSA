nums = [1,2,5,6,7,5,4,3,4,4,6,7,0,5,4,3,1]

freq_map = {}

# method 1
for i in range(0,len(nums)):
    if nums[i] in freq_map:
        freq_map[nums[i]] += 1
    else:
        freq_map[nums[i]] = 1

print(freq_map)

# method 2

for i in range(0, len(nums)):
    freq_map[nums[i]]= freq_map.get(nums[i],0) + 1

print(freq_map)