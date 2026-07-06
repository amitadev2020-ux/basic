class Employee:
    def __init__(self, emp_id, emp_name, basic_salary):
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.basic_salary = basic_salary


class Salary(Employee):
    def calculate_salary(self):
        da = self.basic_salary * 0.35
        hra = self.basic_salary * 0.17
        pf = self.basic_salary * 0.12

        gross_salary = self.basic_salary + da + hra
        net_salary = gross_salary - pf

        print("\n----- Employee Details -----")
        print("Employee ID :", self.emp_id)
        print("Employee Name :", self.emp_name)
        print("Basic Salary :", self.basic_salary)
        print("DA (35%) :", da)
        print("HRA (17%) :", hra)
        print("PF (12%) :", pf)
        print("Gross Salary :", gross_salary)
        print("Net Salary :", net_salary)


# Input from user
emp_id = input("Enter Employee ID: ")
emp_name = input("Enter Employee Name: ")
basic_salary = float(input("Enter Basic Salary: "))

# Create object of derived class
emp = Salary(emp_id, emp_name, basic_salary)
emp.calculate_salary()