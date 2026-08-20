balance = 10000
amount = int(input("Enter Withdrawal Amount: "))

if amount <= balance:
    if amount % 100 == 0:
        print("Transaction Successful")
    else:
        print("Enter Amount in Multiples of 100")
else:
    print("Insufficient Balance")