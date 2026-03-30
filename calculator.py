#Print Statement 
#Input functions 
#Arthematic opperators + , - * , /
# + : is used for addition 
# - : is used for Subtraction
# * : is used for Multiplication
# / : is used for the Deviding
# Conditional Statement : if else elif : used for decision Making 
# Variables And Data Type : that are used for storing the diffrent types of data

#integer data type : Integer data type store Numbers like 45 , 23242, 45000 and similar number.
#Float data type : Float data type store faraction number like 3.41 , 3.43 , 4500.543 

first_value_number = float(input("Enter your First number : "))
second_value_number = float(input("Enter your Second number : "))

print("Choose An opperation: + , - , * , / ")

opperation = input("Enter Any Opperator that wana perform: ")

if opperation == "+":
   print("Result : " , first_value_number + second_value_number)
elif opperation == "-":
   print("Result : ",first_value_number - second_value_number)
elif opperation == "*":
   print("Result : " , first_value_number * second_value_number)
elif opperation == "/":
   if second_value_number != 0:
         print("Results : " , first_value_number / second_value_number)
   else:
         print("Cannot Devide By 0")
else:
   print("You have Enter The Wrong Opperator")
   print("You Have Entered Invalid opperator")

      


