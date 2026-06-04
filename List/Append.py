def add_expense(expense):
    expenses = [100, 250, 75]
    if not isinstance(expense, (int, float)):
        print("Invalid expense amount")
        return
    if expense <= 0:
        print("Expense must be greater than 0")
        return
    expenses.append(expense)
    print("Updated Expenses List:", expenses)



a = float(input("Enter the expense amount to add: "))
add_expense(a)