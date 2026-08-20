age = int(input("Enter Your Age: "))
if age >= 18:
    if age >= 21:
        print("Eligible for Voting and Driving License")
    else:
        print("Eligible for Voting Only")
else:
    print("Not Eligible")