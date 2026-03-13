n= int(input("Enter your age: "))
if n < 13:
    print("You are a child.")
elif n > 13 and n < 20:
    print("You are a teenager.")
elif n > 20 and n < 60:
    print("You are an adult.")
else:
    print("You are a senior citizen.")
