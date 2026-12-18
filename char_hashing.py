s = "asokcmsoidcvehVCSMSIVNsifmajcgBVCCxbzmcvASDFFlotuyerqifdgn"
q = ["a","b","c","d","e","A","B","C"]

hash_list = [0]*127

for char in s:
    ascii_value = ord(char)
    index = ascii_value
    hash_list[index] += 1

result = {}
for char in q:
    ascii_value = ord(char)
    index = ascii_value
    result[char] = hash_list[index]

print(result)