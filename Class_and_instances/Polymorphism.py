class Employee:
    def work(self):
        print("Employee is working")
class Manager(Employee):
    def work(self):
        print("Manager is managing the term")
class Developer(Employee):
    def work(self):
        print("Developer is writing code")

employees = [Employee(), Manager(), Developer()]
for emp in employees:
    emp.work()
    