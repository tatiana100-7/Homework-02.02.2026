s = input()
max_count = 0
for char in s:
    count = s.lower().count(char.lower())
    if count > max_count:
        max_count = count
print(max_count)