from datetime import datetime
from operator import itemgetter


employees = [
    {"emp_id": 101, "name": "Ahmed", "joining_date": "2014-01-01", "salary": 75000, "department": "Back-end"},
    {"emp_id": 102, "name": "Omer", "joining_date": "2017-03-15", "salary": 62000, "department": "Back-end"},
    {"emp_id": 103, "name": "Sara", "joining_date": "2018-05-20", "salary": 58000, "department": "Front-end"},
    {"emp_id": 104, "name": "Layla", "joining_date": "2019-11-10", "salary": 45000, "department": "HR"},
    {"emp_id": 105, "name": "Zaid", "joining_date": "2020-02-01", "salary": 70000, "department": "DevOps"},
    {"emp_id": 106, "name": "Mona", "joining_date": "2015-06-12", "salary": 55000, "department": "Front-end"},
    {"emp_id": 107, "name": "Khalid", "joining_date": "2021-08-30", "salary": 48000, "department": "Back-end"},
    {"emp_id": 108, "name": "Fatima", "joining_date": "2016-04-22", "salary": 64000, "department": "HR"},
    {"emp_id": 109, "name": "Hassan", "joining_date": "2019-01-15", "salary": 59000, "department": "DevOps"},
    {"emp_id": 110, "name": "Noor", "joining_date": "2022-03-10", "salary": 52000, "department": "Front-end"},
    {"emp_id": 111, "name": "Yousef", "joining_date": "2013-12-05", "salary": 80000, "department": "Management"},
    {"emp_id": 112, "name": "Amal", "joining_date": "2018-07-19", "salary": 53000, "department": "HR"},
    {"emp_id": 113, "name": "Ibrahim", "joining_date": "2017-11-02", "salary": 67000, "department": "Back-end"},
    {"emp_id": 114, "name": "Rania", "joining_date": "2020-09-14", "salary": 49000, "department": "Front-end"},
    {"emp_id": 115, "name": "Sami", "joining_date": "2021-05-25", "salary": 72000, "department": "DevOps"},
    {"emp_id": 116, "name": "Huda", "joining_date": "2014-10-10", "salary": 61000, "department": "Back-end"},
    {"emp_id": 117, "name": "Ali", "joining_date": "2019-02-28", "salary": 56000, "department": "Front-end"},
    {"emp_id": 118, "name": "Mariam", "joining_date": "2016-08-05", "salary": 47000, "department": "HR"},
    {"emp_id": 119, "name": "Omar", "joining_date": "2022-01-12", "salary": 68000, "department": "DevOps"},
    {"emp_id": 120, "name": "Salma", "joining_date": "2015-11-30", "salary": 54000, "department": "Front-end"},
    {"emp_id": 121, "name": "Fahad", "joining_date": "2017-06-18", "salary": 63000, "department": "Back-end"},
    {"emp_id": 122, "name": "Lina", "joining_date": "2020-04-03", "salary": 46000, "department": "HR"},
    {"emp_id": 123, "name": "Hamza", "joining_date": "2013-05-20", "salary": 85000, "department": "Management"},
    {"emp_id": 124, "name": "Dina", "joining_date": "2018-12-01", "salary": 57000, "department": "Front-end"},
    {"emp_id": 125, "name": "Adel", "joining_date": "2021-10-15", "salary": 69000, "department": "DevOps"},
    {"emp_id": 126, "name": "Reem", "joining_date": "2016-02-14", "salary": 51000, "department": "Back-end"},
    {"emp_id": 127, "name": "Nasser", "joining_date": "2019-07-07", "salary": 60000, "department": "HR"},
    {"emp_id": 128, "name": "Arwa", "joining_date": "2022-06-22", "salary": 50000, "department": "Front-end"},
    {"emp_id": 129, "name": "Ali", "joining_date": "2014-03-09", "salary": 71000, "department": "DevOps"},
    {"emp_id": 130, "name": "Hana", "joining_date": "2017-09-25", "salary": 52000, "department": "Back-end"},
    {"emp_id": 131, "name": "Tariq", "joining_date": "2020-11-11", "salary": 66000, "department": "Back-end"},
    {"emp_id": 132, "name": "Jana", "joining_date": "2015-08-18", "salary": 44000, "department": "HR"},
    {"emp_id": 133, "name": "Waleed", "joining_date": "2021-01-30", "salary": 73000, "department": "DevOps"},
    {"emp_id": 134, "name": "Maha", "joining_date": "2018-04-05", "salary": 59000, "department": "Front-end"},
    {"emp_id": 135, "name": "Ziyad", "joining_date": "2013-09-12", "salary": 90000, "department": "Management"},
    {"emp_id": 136, "name": "Basma", "joining_date": "2016-12-20", "salary": 48000, "department": "HR"},
    {"emp_id": 137, "name": "Mansour", "joining_date": "2019-10-02", "salary": 62000, "department": "Back-end"},
    {"emp_id": 138, "name": "Nada", "joining_date": "2022-08-14", "salary": 53000, "department": "Front-end"},
    {"emp_id": 139, "name": "Faisal", "joining_date": "2014-05-27", "salary": 74000, "department": "DevOps"},
    {"emp_id": 140, "name": "Rawan", "joining_date": "2017-01-08", "salary": 55000, "department": "Back-end"},
    {"emp_id": 141, "name": "Majed", "joining_date": "2020-06-30", "salary": 67000, "department": "Back-end"},
    {"emp_id": 142, "name": "Safa", "joining_date": "2015-02-10", "salary": 46000, "department": "HR"},
    {"emp_id": 143, "name": "Anas", "joining_date": "2021-12-05", "salary": 70000, "department": "DevOps"},
    {"emp_id": 144, "name": "Layan", "joining_date": "2018-10-22", "salary": 58000, "department": "Front-end"},
    {"emp_id": 145, "name": "Bader", "joining_date": "2013-07-15", "salary": 82000, "department": "Management"},
    {"emp_id": 146, "name": "Yara", "joining_date": "2016-05-03", "salary": 49000, "department": "HR"},
    {"emp_id": 147, "name": "Sultan", "joining_date": "2019-04-18", "salary": 61000, "department": "Back-end"},
    {"emp_id": 148, "name": "Maya", "joining_date": "2022-10-30", "salary": 54000, "department": "Front-end"},
    {"emp_id": 149, "name": "Turki", "joining_date": "2014-12-12", "salary": 76000, "department": "DevOps"},
    {"emp_id": 150, "name": "Ghadah", "joining_date": "2017-08-01", "salary": 56000, "department": "Back-end"}
]
## I added theese entries with ai help to make the total 50 entries

def is_valid_date(date_str):

    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def list_all_employees():

    print("\n--- Employee List ---")
    print(f"{'ID':<10}{'Name':<20}{'Joining Date':<15}{'Salary':<10}{'Department':<15}")
    print("-" * 70)
    for emp in employees:
        print(f"{emp['emp_id']:<10}{emp['name']:<20}{emp['joining_date']:<15}{emp['salary']:<10}{emp['department']:<15}")

def sort_employees():
    if not employees:
        print("\nNo employees found.")
        return
    
    print("\n--- Sort Employees ---\n")
    while True:
        print("How would you like to sort the employees?")
        print("1. Sort by Id")
        print("2. Sort by Name")
        print("3. Sort by Salary")
        choice = input("Select an option (1-3) or 'q' to return to main menu: ")
        if choice == '1':
            employees.sort(key=itemgetter('emp_id'))
        elif choice == '2':
            employees.sort(key=itemgetter('name'))
        elif choice == '3':
            employees.sort(key=itemgetter('salary'), reverse=True)
        elif choice.lower() == 'q':
            return
        else:
            print("invalid option.")
        print(f"{'ID':<10}{'Name':<20}{'Joining Date':<15}{'Salary':<10}{'Department':<15}")
        print("-" * 70)
        for emp in employees:
            print(f"{emp['emp_id']:<10}{emp['name']:<20}{emp['joining_date']:<15}{emp['salary']:<10}{emp['department']:<15}")
        ext = input("\nDo you want to sort again? (y/any key to exit): ").lower()
        if ext != 'y':
            break
        
def add_new_employee():

    print("\n--- Add New Employee ---\n")
    while True:
        emp_id_input = input("Enter Employee ID (or 'q' to return): ")
        if emp_id_input.lower() == 'q': return
        try:
            emp_id_input = int(emp_id_input)
        except ValueError:
            print("Invalid input. Please enter a whole number for the ID.")
            continue
        for emp in employees:
            if emp["emp_id"] == emp_id_input:
                print("Employee ID already exists. Please enter a unique ID.")
                break
        else:
            print("Employee ID is available.")
            break
    while True:
        name_input = input("Enter Employee Name: ")
        if not name_input.replace(" ", "").isalpha():
            print("Invalid name input. Please enter a valid name.")
            continue
        break
    while True:
        joining_date_input = input("Enter Joining Date (YYYY-MM-DD): ")
        if is_valid_date(joining_date_input):
            break
        print("Invalid date format. Please enter date in YYYY-MM-DD format.")
    while True:
        salary_input = input("Enter Salary: ")
        if salary_input.isdigit():
            salary_input = int(salary_input)
            if salary_input > 0:
                break
            print("Salary must be a positive number.")
        else:
            print("Invalid salary input. Please enter a numeric value.")
    department_input = input("Enter Department: ")
    new_employee = {
        "emp_id": emp_id_input,
        "name": name_input,
        "joining_date": joining_date_input,
        "salary": salary_input,
        "department": department_input
    }
    employees.append(new_employee)
    print(f"Employee {name_input} added successfully.")

def view_employee():

    print("\n--- View Employee Menu ---")
    choice = input("\noption 1: view by id \noption 2: view by name\noption 3:return to main menu\nselect an option (1-3): ")
    if choice == '1':
        view_employee_by_id()
    elif choice == '2':
        view_employee_by_name()
    elif choice == '3':
        return
    else:
        print("\nInvalid option, returning to main menu.")


def view_employee_by_id():

    print("\n--- View Employee by ID ---\n")
    while True:
        id_input = input("Enter Employee ID (or 'q' to return to main menu): ")
        if id_input.lower() == 'q':break
        if not id_input.isdigit():
            print("Please enter a valid numeric ID.")
            continue
        id_input = int(id_input)
        for emp in employees:
            if emp["emp_id"] == id_input:
                print(f"\nEmployee ID: {emp['emp_id']}\nName: {emp['name']}\nJoining Date: {emp['joining_date']}\nSalary: {emp['salary']}\nDepartment: {emp['department']}")
                break
        else:
            print("Employee not found.")
        choice = input("\nDo you want to search for another employee? (y/any key to exit): ").lower()
        if choice != 'y':
            break

def view_employee_by_name():

    print("\n--- View Employee by Name ---\n")
    while True:
        found_employees = []
        name_input = input("Enter Employee Name (or 'q' to return to main menu): ")
        if name_input.lower() == 'q':break
        if name_input.isdigit():
            print("Please enter a valid name, not a number.")
            continue
        for emp in employees:
            if emp["name"].lower() == name_input.lower():
                found_employees.append(emp)
        if found_employees:
            for emp in found_employees:
                print(f"\nEmployee ID: {emp['emp_id']}\nName: {emp['name']}\nJoining Date: {emp['joining_date']}\nSalary: {emp['salary']}\nDepartment: {emp['department']}")
        else:
            print("Employee not found.")
        choice = input("\nDo you want to search for another employee? (y/any key to exit): ").lower()
        if choice != 'y':
            break

def update_employee():

    print("\n--- Update Employee ---\n")
    while True:
        id_input = input("Enter Employee ID to update (or 'q' to return to main menu): ")
        if id_input.lower() == 'q':break
        if not id_input.isdigit():
            print("Please enter a valid numeric ID.")
            continue
        id_input = int(id_input)
        employee_found = None
        for emp in employees:
            if emp["emp_id"] == id_input:
                employee_found = emp
                break
        if employee_found is not None:
            choice = input(f"Do you want to update employee {employee_found['name']} (ID: {employee_found['emp_id']})? (y/any key to cancel): ").lower()
            if choice != 'y':
                print("Update cancelled.")
                continue
            print(f"\nCurrent details of Employee ID {employee_found['emp_id']}:\nName: {employee_found['name']}\nJoining Date: {employee_found['joining_date']}\nSalary: {employee_found['salary']}\nDepartment: {employee_found['department']}")
            while True:
                new_name = input("Enter new name (or press Enter to keep current): ")
                if new_name == "":
                    break
                if not new_name.replace(" ", "").isalpha():
                    print("Invalid name input. Please enter a valid name.")
                    continue
                break
            while True:
                new_joining_date = input("Enter new joining date (YYYY-MM-DD) (or press Enter to keep current): ")
                if new_joining_date == "":
                    break
                if is_valid_date(new_joining_date):
                    break
                print("Invalid date format. Please enter date in YYYY-MM-DD format.")
            while True:
                new_salary = input("Enter new salary (or press Enter to keep current): ")
                if new_salary == "" :
                    break
                if new_salary.isdigit():
                    new_salary = int(new_salary)
                    if new_salary > 0:
                        break
                    print("Salary must be a positive number.")
                else:
                    print("Invalid salary input. Please enter a numeric value.")
            new_department = input("Enter new department (or press Enter to keep current): ")
            
            if new_name:
                employee_found['name'] = new_name
            if new_joining_date:
                employee_found['joining_date'] = new_joining_date
            if new_salary:
                employee_found['salary'] = new_salary
            if new_department:
                employee_found['department'] = new_department
            
            print("\nEmployee updated successfully. Updated details:")
            print(f"Employee ID: {employee_found['emp_id']}\nName: {employee_found['name']}\nJoining Date: {employee_found['joining_date']}\nSalary: {employee_found['salary']}\nDepartment: {employee_found['department']}")
        else:
            print("Employee not found.")
        choice = input("\nDo you want to update another employee? (y/any key to exit): ").lower()
        if choice != 'y':
            break


def delete_employee():
    print("\n--- Delete Employee ---\n")
    while True:
        id_input = input("Enter Employee ID to delete (or 'q' to return to main menu): ")
        if id_input.lower() == 'q':break
        if not id_input.isdigit():
            print("Please enter a valid numeric ID.")
            continue
        id_input = int(id_input)
        employee_found = None
        for idx ,emp in enumerate(employees):
            if emp["emp_id"] == id_input:
                employee_found = idx
                break
        if employee_found is not None:
            confirm = input(f"Are you sure you want to delete employee {employees[employee_found]['name']} (ID: {employees[employee_found]['emp_id']})? (y/any key to cancel): ").lower()
            if confirm == 'y':
                del employees[employee_found]
                print("Employee deleted successfully.")
            else:
                print("Deletion cancelled.")
        else:
            print("Employee not found.")
        choice = input("\nDo you want to delete another employee? (y/any key to exit): ").lower()
        if choice != 'y':
            break


def department_analytics():
    print("\n--- Department Analytics ---\n")
    if not employees:
        print("\nError: No employees in the system to analyze.")
        return
    stats = {}
    for emp in employees:
        dept = emp["department"]
        salary = emp["salary"]
        if dept not in stats:
            stats[dept] = {"count": 1, "total_salary": salary}
        else:
            stats[dept]["count"] += 1
            stats[dept]["total_salary"] += salary

    for dept, info in stats.items():
        if info ["count"] == 0:
            avg_salary = 0
        else:
            avg_salary = info["total_salary"] / info["count"]
        print(f"Department: {dept}")
        print(f"Employee Count: {info['count']}")
        print(f"Total Salary: {info['total_salary']}")
        print(f"Average Salary: {avg_salary:.2f}\n")


def join_date_analytics():
    print("\n--- Join Date Analytics ---\n")
    if not employees:
        print("\nError: No employees in the system to analyze.")
        return
    earliest_joining = employees[0]
    latest_joining = employees[0]
    for emp in employees:
        if emp["joining_date"] < earliest_joining["joining_date"]:
            earliest_joining = emp
        if emp["joining_date"] > latest_joining["joining_date"]:
            latest_joining = emp

    print(f"Earliest Joining Employee: {earliest_joining['name']} on {earliest_joining['joining_date']}")
    print(f"Latest Joining Employee: {latest_joining['name']} on {latest_joining['joining_date']}")


def salary_analytics():
    print("\n--- Salary Analytics --- \n")
    if not employees:
        print("\nError: No employees in the system to analyze.")
        return
    highest_paid = employees[0]
    lowest_paid = employees[0]
    total_paid = 0

    for emp in employees:
        if emp["salary"] > highest_paid["salary"]:
            highest_paid = emp
        if emp["salary"] < lowest_paid["salary"]:
            lowest_paid = emp
        total_paid += emp["salary"]

    print(f"Highest Paid Employee: {highest_paid['name']} with salary {highest_paid['salary']}")
    print(f"Lowest Paid Employee: {lowest_paid['name']} with salary {lowest_paid['salary']}")
    print(f"Total Salary Paid: {total_paid}")


##-----------------------------------------------------------------------------------

if __name__ == "__main__":
    print("welcome to the Employee Management System")
    while True:
        print("\n--- Main Menu ---\n")
        print("1.List All Employees" \
        "\n2.Sort Employees" \
        "\n3.Add New Employee" \
        "\n4.View Employee" \
        "\n5.Update Employee" \
        "\n6.Delete Employee" \
        "\n7.Department Analytics" \
        "\n8.Join Date Analytics" \
        "\n9.Salary Analytics" \
        "\n10.Exit")
        choice = input("Please select an option (1-10): ")
        if choice == '1':
            list_all_employees()
        elif choice == '2':
            sort_employees()
        elif choice == '3':
            add_new_employee()
        elif choice == '4':
            view_employee()
        elif choice == '5':
            update_employee()
        elif choice == '6':
            delete_employee()
        elif choice == '7':
            department_analytics()
        elif choice == '8':
            join_date_analytics()
        elif choice == '9':
            salary_analytics()
        elif choice == '10':
            print("\nThank you for using the Employee Management System. Goodbye!")
            break
        else:
            print("\nInvalid option, please try again.")

