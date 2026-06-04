import csv
from datetime import datetime

# Create expenses.csv
def create_csv():
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["date", "amount", "category"])
        writer.writerow(["2026-06-01", 500, "Food"])
        writer.writerow(["2026-06-03", 1200, "Transport"])
        writer.writerow(["2026-06-05", 800, "Food"])
        writer.writerow(["2026-06-10", 1500, "Shopping"])
        writer.writerow(["2026-05-25", 700, "Food"])
        writer.writerow(["2026-06-15", 300, "Transport"])

    print("expenses.csv created successfully")


# Analyze expenses
def analyze_expenses():
    try:
        current_month = datetime.now().month
        current_year = datetime.now().year

        expenses = []

        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["amount"] = float(row["amount"])
                row["date"] = datetime.strptime(
                    row["date"], "%Y-%m-%d"
                )

                expenses.append(row)

        current_month_expenses = [
            exp for exp in expenses
            if exp["date"].month == current_month
            and exp["date"].year == current_year
        ]

        category_totals = {}

        for exp in current_month_expenses:
            category = exp["category"]

            if category not in category_totals:
                category_totals[category] = 0

            category_totals[category] += exp["amount"]

        print("\nCurrent Month Expense Summary")
        print("-" * 30)

        for category, total in category_totals.items():
            print(f"{category}: ₹{total:.2f}")

    except FileNotFoundError:
        print("expenses.csv file not found")

    except ValueError:
        print("Invalid data found in file")


create_csv()
analyze_expenses()