age = int(input("Enter the age of the person: "))
day = input("Enter the day of the week: ")
if age < 18 and day != "wednesday":
    print("the price of ticket is $8")
elif(age>=18 and day != "wednesday"):
    print("the price is $12")    
elif( age < 18 and day == "wednesday"):
    print("the price is $6")
else:
    print("the price is $10")    