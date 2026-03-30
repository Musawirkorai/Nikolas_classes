name = input("Enter your name: ")
balance = float(input("Enter your balance : "))
withdraw_amount = float(input("Enter the withdraw Amount: "))

if withdraw_amount <= balance:
   balance = balance - withdraw_amount

   print("Withdraw Succesfull")
   print("New balance : ",balance)
else: 
   print("invalid Amount balance is low...!")

print("Thankyou " ,name)