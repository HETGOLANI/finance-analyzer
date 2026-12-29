
# Personal Finance Analyzer
# Author: Het Golani
# Version: 0.1

print("Welcome to Finance Analyzer")

income = float(input("Enter monthly income: "))
expenses = float(input("Enter monthly expenses: "))

savings = income - expenses

print("\n--- Financial Summary ---")
print(f"Income: Rs. {income:.2f}")
print(f"Expenses: Rs. {expenses:.2f}")
print(f"Savings: Rs. {savings:.2f}")

if savings > 0:
    print("You have saved money!")
elif savings == 0:
    print("You have no savings.")
else:
    print("Your expenses exceed your income.")
