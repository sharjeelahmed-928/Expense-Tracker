# Expense Tracker
# This program asks the user to enter their expenses and then shows the total

expenses = []
total = 0

count = int(input("Enter the number of expenses: "))

for i in range(count):
    try:
        amount = float(input(f"Expense {i + 1}: "))
        expenses.append(amount)
        total = total + amount
    except ValueError:
        print("That's not a valid number, skipping this one.")

# now show all the expenses the user entered
print("\nExpenses:")
for i in range(len(expenses)):
    print(f"{i + 1}. {expenses[i]}")

print("\nTotal Spent:", total)
