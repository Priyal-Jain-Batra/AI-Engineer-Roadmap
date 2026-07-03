class Employee:

    def __init__(self, emp_id, name, salary, designation):
        self.emp_id = emp_id
        self.name = name
        self.salary = salary
        self.designation = designation

    def display(self):
        print("\nEmployee Details")
        print("---------------------------")
        print("Employee ID :", self.emp_id)
        print("Name :", self.name)
        print(f"Salary : ₹{self.salary:,.2f}")
        print(f"Designation : {self.designation}")

emp_id = int(input("Enter Employee ID: "))
name = input("Enter Employee Name: ")
#salary = float(input("Enter Salary: "))
while True:
    salary = float(input("Enter Salary: "))

    if salary >= 0:
        break

    print("Salary cannot be negative.")
designation = input("Enter Designation: ")

employee = Employee(emp_id, name, salary, designation)

employee.display()