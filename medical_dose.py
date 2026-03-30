#Medical Dose Calculator

#this program is devided intoo few seperate parts including data part ,logic part , result part

#Part 1 : we will use input functions to take the user input value 
#Part 2 : we will apply the actual or main logic in this part with mathematical opprators
#Part 3 : we will store the logical results
#Part 4 : we will print the out put results




#taking data as inputs part : 1
patient_name = input("Enter Patient Name : ")
age = int(input(f"Enter age of {patient_name}  : "))
weight = float(input(f"Enter the Weight of {patient_name} in kg : "))

# part:2 Medicine details
medicine_name = input("Enter medicine name: ")
does_per_kg = float(input("Enter does per kilo (mg) : "))
 
#Does Calculation
single_does = weight * does_per_kg

#Frequency for each dose
does_per_day = int(input("How many times per day we have to take the medicine : "))
days = int(input("For How many days : "))


#total calculations
daily_dose = single_does * does_per_day

total_tratment_dose = daily_dose * days

#Empty print statements is used to give some space 
print()
print()
print()

#Part4: Show all the result outputs
print("-----------Prescription Details--------------")
print("Patient Name : " ,patient_name)
print(f"Age of {patient_name} : ",age)
print("Weight : ",weight,"kg")
print("\n Medicine Name : ",medicine_name)
print("Single Dose: ",single_does)
print(f"Daily Dose of medicine {medicine_name}" ,daily_dose,"mg")
print("Total Dose for ",days, "days: ", total_tratment_dose,"mg")
