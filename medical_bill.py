firstmed = input("Enter the Name of first medicine: ")
price1 = int(input(f"Enter the Price of {firstmed} :  "))

secondmed = input("Enter the name of second medicine: ")
price2 = int(input(f"Enter the price of {secondmed} : "))

thirdmed = input("Enter the name of Third medicine : ")
price3 = int(input(f"Enter the price of {thirdmed} : "))

totalamount = price1 + price2 + price3


print("The first medicine is : ",firstmed)
print("The price of first medicine is : ",price1)
print("The Second medicine is : ",secondmed)
print("The price of second medicine : " ,price2)
print("The price of third medicine : ",thirdmed)
print("The price of third medicine : ", price3)
print("The total price of All Medicine is : ",totalamount)



if totalamount >= 500:
   print("Your bill is expenisive")
elif totalamount >= 400:
   print("Your Bill is slightly more")
elif totalamount >= 300:
   print("Your bill is ok .")
else:
   print("Your bill is low and less expensive")