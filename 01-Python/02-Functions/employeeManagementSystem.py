employees = [
    {
        "id": 121,
        "name": "Priyal",
        "salary": 4000000.0,
        "designation": "Android AI Architect"
    },
    {
        "id": 122,
        "name": "Khushvi",
        "salary": 3500000.0,
        "designation": "iOS AI Engineer"
    },
    {
        "id": 123,
        "name": "Rohit",
        "salary": 5500000.0,
        "designation": "Product Engineer"
    }
]

def add_employee():
    new_employee = {
    "id": int(input("Enter Employee ID: ")),
    "name": input("Enter Employee Name: "),
    "salary": float(input("Enter Salary: ")),
    "designation": input("Enter Designation: ")
    }
    
    employees.append(new_employee)
    print("\n New employee added successfully!")

def delete_employee():
    del_id = int(input("Enter Employee ID to remove: "))
    for employee in employees:
            if employee["id"] == del_id:
                employees.remove(employee)
                print("Employee deleted successfully!")
                return
    print("Employee not found.")

def view_employee():
    print("\n Employee List:")
    # Check if the list is empty first
    if not employees:
        print("No employees found.")
        return
        
    # Loop through and print every employee
    for employee in employees:
        print("-" * 40)
        print(f"ID          : {employee['id']}")
        print(f"Name        : {employee['name']}")
        print(f"Salary      : {employee['salary']}")
        print(f"Designation : {employee['designation']}")
   

def search_employee():
    try:
        search_id = int(input("Enter Employee ID to search: "))
        for employee in employees:
         if employee["id"] == search_id:
            print("-" * 40)
            print(f"ID          : {employee['id']}")
            print(f"Name        : {employee['name']}")
            print(f"Salary      : {employee['salary']}")
            print(f"Designation : {employee['designation']}")
            return
        print("Employee not found.")

    except ValueError:
        print("Invalid input. Please enter a valid Employee ID.")
        return

    
def main():
    while True:
        print("\n\n========== Employee Management System ==========")
        print(" 1. Add Employee")
        print(" 2. View Employee Details")
        print(" 3. Search Employee")
        print(" 4. Delete Employee")
        print(" 5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            view_employee()
        elif choice == "3":
            search_employee()
        elif choice == "4":
            delete_employee()
        elif choice == "5":
            print("\n Thank you for using the Employee Management System!")
            break
        else:
            print("\n Invalid choice. Please try again.")
            
main()