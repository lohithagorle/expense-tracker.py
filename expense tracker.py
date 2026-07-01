# Expense Tracker in Python

print("===== Expense Tracker =====")

expenses = []
total = 0

# Number of expenses
n = int(input("Enter the number of expenses: "))

# Input expenses
for i in range(n):
    expense = float(input(f"Enter expense {i + 1}: "))
    expenses.append(expense)
    total += expense

# Display expenses
print("\n===== Expense Summary =====")
for i in range(n):
    print(f"Expense {i + 1}: ₹{expenses[i]}")

print("----------------------------")
print("Total Expenses: ₹", total)
print("Average Expense: ₹", round(total / n, 2))

# Budget check
budget = float(input("\nEnter your monthly budget: ₹"))

if total > budget:
    print("⚠️ You have exceeded your budget!")
elif total == budget:
    print("✅ You have used your entire budget.")
else:
    print("✅ You are within your budget.")
    print("Remaining Budget: ₹", budget - total)

print("\nThank you for using the Expense Tracker!")# Expense Tracker in Python

print("===== Expense Tracker =====")

expenses = []
total = 0

# Number of expenses
n = int(input("Enter the number of expenses: "))

# Input expenses
for i in range(n):
    expense = float(input(f"Enter expense {i + 1}: "))
    expenses.append(expense)
    total += expense

# Display expenses
print("\n===== Expense Summary =====")
for i in range(n):
    print(f"Expense {i + 1}: ₹{expenses[i]}")

print("----------------------------")
print("Total Expenses: ₹", total)
print("Average Expense: ₹", round(total / n, 2))

# Budget check
budget = float(input("\nEnter your monthly budget: ₹"))

if total > budget:
    print("⚠️ You have exceeded your budget!")
elif total == budget:
    print("✅ You have used your entire budget.")
else:
    print("✅ You are within your budget.")
    print("Remaining Budget: ₹", budget - total)

print("\nThank you for using the Expense Tracker!")
