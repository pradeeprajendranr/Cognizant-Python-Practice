class Employee:
    def __init__(self, salary):
        self.salary = salary

    def apply_bonus(self, amount):
        if amount<=0:
            print("Invalid bonus amount")
            return self
        self.salary += amount
        return self
    
    def display_salary(self):
        print(f"Employee Salary: {self.salary}")
        return self
    
employee = Employee(50000).apply_bonus(5000).apply_bonus(3000).display_salary()
