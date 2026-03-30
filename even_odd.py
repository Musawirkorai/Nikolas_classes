#odd number are : 1 , 3, 5, 7 ,9 ,11 .......
# even number : 2,4 5 ,6 ,8 ,10 ,12.........
# variables: are like container which are used to store data
# datatypes :float , integer ,boolean , char are used to seprate diffrent types of data...

#condiotional Statement : are used to make decission if , else , elif


# number_to_be_cheked = int(input("Enter any number that you want to chek : "))

# if number_to_be_cheked % 2 == 0:
#    print(f"The number is Even: {number_to_be_cheked}")
# else: 
#    print(f"The Number {number_to_be_cheked} is odd")




num1 = int(input("Enter first number : "))
num2 = int(input("Enter the second number : "))

if num1 > num2:
   print("First Number is greater .......!")
elif num2 > num1:
   print("Second Number is greater ........!")
else:
   print("Both Number are equal........!")