s = "kalpana"
char_count = {} 
for char in s:
    if char in char_count:
        char_count[char] += 1
    else:
        char_count[char] = 1
print("character occurances:")
for char, count in char_count.items():
    print(f"{char} : {count}")