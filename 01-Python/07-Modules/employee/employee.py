employees = [
    {"id": 101, "name": "Priyal"},
    {"id": 102, "name": "Rohit"},
]

def show_all():
    for employee in employees:
        print(employee)

def search(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            print(employee)
            return
    print("Employee not found")