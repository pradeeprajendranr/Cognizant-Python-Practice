class Employee:
    def __init__(self, name):
        self.name = name

    def display_info(self):
        print(f"Employee Name: {self.name}")

employees = [
    Employee("John"),
    Employee("Alice"),
    Employee("Peter")
]

print("Employee Roster:")
for emp in employees:
    emp.display_info()