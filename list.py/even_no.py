nums = []
for i in range(5):
    n = int(input("enter a no: "))
    nums.append(n)

    for n in nums:
        if n % 2 == 0:
            print(n)
            