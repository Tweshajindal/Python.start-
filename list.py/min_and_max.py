nums = [4, 8, 1, 9, 3]
largest = nums[0]
smallest = nums[0]
for num in nums:
    if num > largest:
        largest = num
    elif num < smallest:
        smallest = num

print("Largest:", largest)        
print("Smallest:", smallest)        