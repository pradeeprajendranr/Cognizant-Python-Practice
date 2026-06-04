def update_employee(emp1, emp2):
    if not isinstance(emp1, dict) or not isinstance(emp2, dict):
        print("Invalid input")
        return
    emp1.update(emp2)
    print("Updated Employee Data:")
    print(emp1)

employee1 = {"id": 101,"name": "John"}
employee2 = {"department": "IT","salary": 50000}
update_employee(employee1, employee2)