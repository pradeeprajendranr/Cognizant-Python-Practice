import csv
def analyze_employees():
    try:
        employees = []

        with open("employees.csv", "r") as file:
            reader = csv.DictReader(file)

            for row in reader:
                row["salary"] = int(row["salary"])
                employees.append(row)

        high_salary = [
            emp for emp in employees
            if emp["salary"] > 50000
        ]

        average_salary = sum(
            emp["salary"] for emp in employees
        ) / len(employees)

        print("Employees with Salary > 50000")
        for emp in high_salary:
            print(emp)

        print(f"\nAverage Salary: {average_salary:.2f}")

    except FileNotFoundError:
        print("employees.csv not found")

with open("employees.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["id", "name", "salary"])
    writer.writerow([101, "John", 45000])
    writer.writerow([102, "Alice", 60000])
    writer.writerow([103, "Peter", 70000])
    writer.writerow([104, "Mary", 50000])
    writer.writerow([105, "David", 80000])

print("employees.csv created successfully")
analyze_employees()