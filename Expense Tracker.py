# import json
# import os
#
# class ExpenseTracker:
#     test = []
#     def AddExpense(self):
#        Category = input("Please enter the category of the Expense Tracker: ").upper()
#        if Category == "":
#            print("Invalid category of the Expense Tracker")
#        elif Category == "FOOD":
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 add = int(input("Please enter the amount of the Expense: "))
#             with open(f'{Category}.json', 'w') as file:
#                 data.append(add)
#             json.dump(data, file)
#             print("Added Expenses Successfully ")
#        elif Category == "TRANSPORT":
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 add = int(input("Please enter the amount of the Expense: "))
#             with open(f'{Category}.json', 'w') as file:
#                 data.append(add)
#                 json.dump(data, file)
#             print("Added Expenses Successfully ")
#        elif Category == "SHOPPING":
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 add = int(input("Please enter the amount of the Expense: "))
#             with open(f'{Category}.json', 'w') as file:
#                 data.append(add)
#                 json.dump(data, file)
#             print("Added Expenses Successfully ")
#        elif Category == "BILLS":
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 add = int(input("Please enter the amount of the Expense: "))
#             with open(f'{Category}.json', 'w') as file:
#                 data.append(add)
#                 json.dump(data, file)
#             print("Added Expenses Successfully ")
#        elif Category == "SCHOOL":
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 add = int(input("Please enter the amount of the Expense: "))
#             with open(f'{Category}.json', 'w') as file:
#                 data.append(add)
#                 json.dump(data, file)
#             print("Added Expenses Successfully ")
#     def MonthlyReport(self):
#         Category = input("Please enter the category of the Expense Tracker: ")
#         with open(f'{Category}.json', 'r+') as file:
#             data = json.load(file)
#         print(data)
#     def HighestExpense(self):
#         Category = input("Please enter the category of the Expense Tracker: ")
#         if not os.path.exists(f'{Category}.json'):
#             print("Invalid category of the Expense Tracker")
#         else:
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 print(max(data))
#     def LowestExpense(self):
#         Category = input("Please enter the category of the Expense Tracker: ")
#         if not os.path.exists(f'{Category}.json'):
#             print("Invalid category of the Expense Tracker")
#         else:
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 print(min(data))
#     def TotalExpense(self):
#         Category = input("Please enter the category of the Expense Tracker: ")
#         if not os.path.exists(f'{Category}.json'):
#             print("Invalid category of the Expense Tracker")
#         else:
#             with open(f'{Category}.json', 'r+') as file:
#                 data = json.load(file)
#                 print(sum(data))
#
# class Categories(ExpenseTracker):
#     def category(self):
#         print("Food")
#         print("Transport")
#         print("Shopping")
#         print("Bills")
#         print("School")
#         print("Exit")
#     def Expenses(self):
#         print("1. Add Expense")
#         print("2. Monthly Report")
#         print("3. Highest Expense")
#         print("4. Lowest Expense")
#         print("5. Total Expense")
#         print("6. Exit")
#
# print("(((((((((((((((((((((WELCOME TO OUR EXPENSE TRACKER))))))))))))))))))))))")
# employee = Categories()
# while True:
#     employee.Expenses()
#     option = int(input("Please enter your option: "))
#     if option == 1:
#         print("You chose to Add an Expense ")
#         employee.category()
#         employee.AddExpense()
#     elif option == 2:
#         print("You chose to Monthly Report")
#         employee.category()
#         employee.MonthlyReport()
#     elif option == 3:
#         print("You chose to Highest Expense")
#         employee.category()
#         employee.HighestExpense()
#     elif option == 4:
#         print("You chose to Lowest Expense")
#         employee.category()
#         employee.LowestExpense()
#     elif option == 5:
#         print("You chose to Total Expense")
#         employee.category()
#         employee.TotalExpense()
#     elif option == 6:
#         print("You chose to Exit")
#         break
import os
print(os.getcwd())