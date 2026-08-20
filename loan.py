age = int(input("Enter Age: "))
salary = int(input("Enter Salary: "))

if age >= 18:
    if salary >= 25000:
        print("Eligible for Loan")
    else:
        print("Salary is too low")
else:
    print("Not Eligible")