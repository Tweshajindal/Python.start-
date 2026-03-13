nums = [10, 20, 5, 8, 20]

largest = second = float('-inf')
for n in nums:
    if n>largest:
        second = largest 
        largest = n
    elif largest > n > second:
        second = n      
print("Second largest number is:", second)