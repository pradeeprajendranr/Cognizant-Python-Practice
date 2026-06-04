def net_worth(salary, tax):
    if salary < 0:
        return "Salary cannot be negative."
    if tax < 0 or tax > 1:
        return "Tax percentage must be between 0 and 1."
    net_salary = salary - (salary * tax);
    return net_salary;

salary = float(input("Enter your salary: "))
tax = float(input("Enter your tax percentage: ")) 
y=net_worth(salary, tax)  
print(f"Your net worth is: {y:.2f}")
print("The net-worth :{0:.2f}".format(net_worth(salary, tax)))