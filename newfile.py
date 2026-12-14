class Employee:
    def __init__(self, emp_id, name, salary):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary

    def display(self):
        print(f"ID: {self.emp_id}")
        print(f"Name: {self.name}")
        print(f"Salary: {self.salary}")
        print("-" * 30)


class EmployeeManager:
    def __init__(self):
        self.employees = {}

    def add_employee(self, emp):
        if emp.emp_id in self.employees:
            print("Employee already exists!")
        else:
            self.employees