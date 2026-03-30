name = input("Enter the Name of Patient : ")
age = int(input("Enter the age of the patient : "))
temp = float(input("Enter The Temprature of Patient : "))

if temp > 37.5:
   print("Name of Patient : ",name)
   print("Fever : Positive")
   print("Take Rest And Some Medicine")
   
else:
   print("Name of patient : ",name)
   print("Fever : Negative")
   print("Enjoy Your Health is good")
