
s = "azyxyyzaaaa"
q = ["a", "a", "y", "x"]

# using list 

# hash_list = [0]*26

# for ch in s:
#     ascii_val = ord(ch)
#     index = ascii_val-97
#     hash_list[index] += 1

# for ch in q:
#     ascii_val = ord(ch)
#     index = ascii_val-97
#     print(ch , ":",hash_list[index])


# using dictonaries 

hash_map = {}

for ch in s:
    hash_map[ch] = hash_map.get(ch,0)+1

for ch in q:
    print(ch, ":", hash_map.get(ch,0))