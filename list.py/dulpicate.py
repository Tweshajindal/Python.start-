nums = [1,2,3,3,4,3,5,4,6]
unique = []
for n in nums:
    if n not in unique:
        unique.append(n)
print(unique)