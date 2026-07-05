employee = [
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

import json

def write_to_file():
    try:
        with open("employee.json", "w", encoding="utf-8") as file:
            json.dump(employee, file, indent=4, ensure_ascii=False)
            print("✓ Employee data saved successfully.")
    except Exception as e:
        print(f"An error occurred while writing: {e}")


def read_all_employee_name_from_file():
    try:
        with open("employee.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            for employee in data:
             print(employee['name'])
            
    except FileNotFoundError as e:
        print("Error:", "employee.json file not found. Please create the file first.")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")

def search_employee_by_id_from_file(employee_id):
    try:
        with open("employee.json", "r", encoding="utf-8") as file:
            data = json.load(file)
            for employee in data:
                if employee['id'] == employee_id:
                    print("-" * 40)
                    print(f"ID          : {employee['id']}")
                    print(f"Name        : {employee['name']}")
                    print(f"Salary      : {employee['salary']}")
                    print(f"Designation : {employee['designation']}")
                    return
            print("Employee not found.")
    except FileNotFoundError as e:
        print("Error:", "employee.json file not found. Please create the file first.")
    except Exception as e:
        print(f"An error occurred while reading the file: {e}")


def main():
    while True:
        print("\n\n========== Employee Management System ==========")
        print(" 1. Save Employee Data to File")
        print(" 2. Read All Employee Names from File")
        print(" 3. Search Employee by ID from File")
        print(" 4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            write_to_file()
        elif choice == "2":
            read_all_employee_name_from_file()
        elif choice == "3":
            employee_id = int(input("Enter Employee ID: "))
            search_employee_by_id_from_file(employee_id)
        elif choice == "4":
            print("\n Thank you!")
            break
        else:
            print("\n Invalid choice. Please try again.")

main()