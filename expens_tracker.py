#Array : is a fundamental tool to tht  store a collection of items
#Functions : functions used to perfrom a specific task
#Loops:loops are used to perform repeatitive task
# Conditional Statements: to chek the specific condition is satissied or not and what to do if a condition is satisfied
#User Inputs: user input are used to tae input similarly to the usage of this concept in our last classes

expenses = []

def add_expense():
   name = input("Enter expense name: ")
   amount= float(input("Enter the amount: "))
   expense = {
      "name" : name,
      "amount" : amount
   }

   expenses.append(expense)
   print("Expense Aded sucessfully")



def view_expenses():
   if not expenses:
      print("No Expenses Record Found")
      return
   
   print("-----All Expeses---------")
   for i , exp in enumerate(expenses, start = 1):
      print(f"{i} . {exp['name']} - ${exp['amount']:.2f} ")
      print()

def total_expense():
   total = sum(exp["amount"] for exp in expenses)
   print(f"\n Total Expense {total:.2f}")


def main():
   while True:
      print("=======Expense Tracker===========")
      print("1. Add Expense")
      print("2. View Expense")
      print("Total Expense")

      choice = input("Choose an option.")
      if choice =="1":
         add_expense()
      elif choice =="2":
         view_expenses()
      elif choice =="3":
         total_expense()
      elif choice =="4":
         print("Exit The Program Sucessful")
         break
      else:
         print("Invalid Input Choice")

main()
