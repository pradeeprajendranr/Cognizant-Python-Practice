class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    @classmethod
    def from_string(cls, emp_str):
        try:
            name, salary = emp_str.split(",")
            salary = int(salary)
            return cls(name,salary)
        except ValueError:
            print("Invalid employee string format")
            return None
        
emp_str = input("Enter employee details (name,salary): ")
employee = Employee.from_string(emp_str)
print(f"Employee Name: {employee.name}, Salary: {employee.salary}")