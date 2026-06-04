def get_salary(department, employee):
    employees = {"IT": {"John": 50000,"Peter": 60000},"HR": {"Alice": 45000,"Mary": 55000}}
    if department not in employees:
        print("Department not found")
        return
    if employee not in employees[department]:
        print("Employee not found")
        return
    salary = employees[department][employee]
    print(f"{employee}'s Salary: {salary}")


dept = input("Enter the department: ")
name = input("Enter the employee name: ")
get_salary(dept, name)