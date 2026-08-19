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

class DuplicateIDError(Exception):
    """Custom exception raised when an employee ID already exists."""
    pass

def add_employee():
    print("\n--- Add New Employee ---")
    try:
        # Prevent crash if user types text for ID
        # 1. Invalid ID → ValueError
        emp_id = int(input("Enter Employee ID: "))
        
        # Check if ID already exists to prevent duplicates
        # 2. Duplicate ID → Custom Exception
        if any(emp["id"] == emp_id for emp in employees):
            raise DuplicateIDError("An employee with this ID already exists!")
            
        name = input("Enter Employee Name: ")
        
        # Prevent crash if user types text for Salary
        # 3. Invalid Salary → ValueError
        salary = float(input("Enter Salary: "))
        designation = input("Enter Designation: ")

        # 4. Successful Addition
        new_employee = {
            "id": emp_id,
            "name": name,
            "salary": salary,
            "designation": designation
        }
        
        employees.append(new_employee)
        print("\nNew employee added successfully!")
        
    except ValueError:
        print("Error: ID must be a whole number and Salary must be a valid number.")
    except DuplicateIDError as e:
        print(f"Error: {e}")

def delete_employee():
    print("\n--- Delete Employee ---")
    try:
        # 1. Invalid ID → ValueError
        del_id = int(input("Enter Employee ID to remove: "))
        for employee in employees:
            if employee["id"] == del_id:
                employees.remove(employee)
                print("Employee deleted successfully!")
                return

        # 2. Employee Not Found → Handled Condition
        print("Employee not found.")

    except ValueError:
        print("Error: Please enter a valid numerical ID.")

def view_employee():
    print("\nEmployee List:")
    if not employees:
        print("No employees found.")
        return
        
    for employee in employees:
        print("-" * 40)
        print(f"ID          : {employee['id']}")
        print(f"Name        : {employee['name']}")
        print(f"Salary      : {employee['salary']:,}")  # Added comma formatting for salaries
        print(f"Designation : {employee['designation']}")

def search_employee():
    print("\n--- Search Employee ---")
    try:
        # 1. Invalid ID → ValueError
        search_id = int(input("Enter Employee ID to search: "))

        for employee in employees:
            if employee["id"] == search_id:
                print("-" * 40)
                print(f"ID          : {employee['id']}")
                print(f"Name        : {employee['name']}")
                print(f"Salary      : {employee['salary']:,}")
                print(f"Designation : {employee['designation']}")
                return

        # 2. Employee Not Found → Handled Condition
        print("Employee not found.")

    except ValueError:
        print("Error: Please enter a valid numerical ID.")

# Example menu loop to run the program
def main():
    while True:
        print("\n" + "="*20 + " MENU " + "="*20)
        print("1. View All Employees")
        print("2. Add Employee")
        print("3. Search Employee")
        print("4. Delete Employee")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ")
        if choice == '1':
            view_employee()
        elif choice == '2':
            add_employee()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            delete_employee()
        elif choice == '5':
            print("Exiting program. Goodbye!")
            break
        else:
            print("Invalid choice! Please select between 1 and 5.")

if __name__ == "__main__":
    main()