import requests

try:
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users",
        timeout=10
    )
    response.raise_for_status()
    print(response.status_code)
    users = response.json()
except requests.exceptions.RequestException as e:
    print("API Error:", e)
    users = []

def find_company_by_employee_name_from_json(employee_name):
    for employee in users:
        if employee['name'].lower() == employee_name.lower():
            print()
            print(employee['company']['name'])
            return
    print("Employee not found.")

def print_website_of_employees_from_json():
    for employee in users:
        print()
        print(f"Employee Name  : {employee['name']}")
        print(f"Website        : {employee['website']}")

def sort_employees_by_name_from_json():
    sorted_users = sorted(users, key=lambda x: x['name'])
    for employee in sorted_users:
        print(employee['name'])

def show_users_by_domain(domain):
    for employee in users:
        if employee["email"].endswith(domain):
            print(employee["name"])
            return
    print("Employee not found of this domain.")

def find_employee_from_city_name_from_json(city_name):
    for employee in users:
        if employee['address']['city'].lower() == city_name.lower():
            print()
            print(employee['name'])
            return
    print("Employee not found.")

def find_employee_by_company_name_from_json(company_name):
    for employee in users:
        if employee['company']['name'].lower() == company_name.lower():
            print("-" * 40)
            print(f"Employee Name  : {employee['name']}")
            print(f"Email          : {employee['email']}")
            return
    print("Employee not found.")

def show_only_user_names_from_json():
    for employee in users:
        print(employee['name'])

def count_employees_from_json():
    print(f"Total Users = {len(users)}")

def search_employee_by_id_from_json(employee_id):
    for employee in users:
        if employee['id'] == employee_id:
            print("-" * 40)
            print(f"Name        : {employee['name']}")
            print(f"Email       : {employee['email']}")
            print(f"Phone       : {employee['phone']}")
            print(f"Website     : {employee['website']}")
            print(f"Company     : {employee['company']['name']}")
            print(f"City        : {employee['address']['city']}")
            return
    print("Employee not found.")

def read_all_employee_name_from_json():
    for employee in users:
        print(employee['name'])


def read_all_phone_numbers_from_json():
    for employee in users:
        print()
        print(employee['name'])
        print(f"Phone       : {employee['phone']}")

def read_all_employee_name_email_city_from_json():
    for employee in users:
        print("-" * 40)
        print(f"Name        : {employee['name']}")
        print(f"Email       : {employee['email']}")
        print(f"City        : {employee['address']['city']}")


def read_all_employee_name_email_companyName_from_json():
    for employee in users:
        print("-" * 40)
        print(f"Name        : {employee['name']}")
        print(f"Email       : {employee['email']}")
        print(f"Company Name: {employee['company']['name']}")


def main():
    while True:
        print("\n\n========== Employee Management System ==========")
        print(" 1. Read All Employee Names from File")
        print(" 2. Read All Employee Names,Emails and Cities from File")
        print(" 3. Read All Employee Names,Emails and Companies from File")
        print(" 4. Read All Employee Names and Phone Numbers from File")
        print(" 5. Search Employee by ID from File")
        print(" 6. Count Employees from Json File")
        print(" 7. Show Only User Names from Json File")
        print(" 8. Find Employee by Company Name")
        print(" 9. Show Users by Email Domain from Json File")
        print(" 10. Find Employee by City Name")
        print(" 11. Sort Employees by Name")
        print(" 12. Print Website of Employees")
        print(" 13. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            read_all_employee_name_from_json()
        elif choice == "2":
            read_all_employee_name_email_city_from_json()
        elif choice == "3":
            read_all_employee_name_email_companyName_from_json()
        elif choice == "4":
            read_all_phone_numbers_from_json()
        elif choice == "5":
            try:
                employee_id = int(input("Enter Employee ID: "))     
                search_employee_by_id_from_json(employee_id)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "6":
            count_employees_from_json()
        elif choice == "7":
            show_only_user_names_from_json()
        elif choice == "8":
            try:
                company_name = input("Enter Company Name: ")
                find_employee_by_company_name_from_json(company_name)
            except ValueError:
                print("Please enter a valid company name.")
        elif choice == "9": 
            try:
                domain = input("Enter Domain:")
                show_users_by_domain(domain)
            except ValueError:
                print("Please enter a valid domain")
        elif choice == "10":
            try:
                city_name = input("Enter City: ")
                find_employee_from_city_name_from_json(city_name)
            except ValueError:
                print("Please enter a valid city name.")
        elif choice == "11":
            sort_employees_by_name_from_json()
        elif choice == "12":
            print_website_of_employees_from_json()
        elif choice == "13":
            print("\n Thank you!")
            break
        else:
            print("\n Invalid choice. Please try again.")

main()
