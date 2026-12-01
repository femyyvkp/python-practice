import csv
import os

FILE_NAME = "employees.csv"


def add_employee():
    emp_id = input("Enter employee ID: ")
    name = input("Enter employee name: ")
    salary = input("Enter salary: ")

    file_exists = os.path.exists(FILE_NAME)

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if not file_exists or os.path.getsize(FILE_NAME) == 0:
            writer.writerow(["ID", "Name", "Salary"])

        writer.writerow([emp_id, name, salary])

    print("Employee added successfully!")


def show_employees():
    if not os.path.exists(FILE_NAME):
        print("No employee records found.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        rows = list(reader)

    if len(rows) <= 1:
        print("No employee records found.")
        return

    print("\n===== EMPLOYEE RECORDS =====")

    for row in rows:
        print(" | ".join(row))


def search_employee():
    emp_id = input("Enter employee ID to search: ")

    if not os.path.exists(FILE_NAME):
        print("No records found.")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        for employee in reader:
            if employee["ID"] == emp_id:
                print("\nEmployee Found!")
                print("ID:", employee["ID"])
                print("Name:", employee["Name"])
                print("Salary:", employee["Salary"])
                return

    print("Employee not found.")


while True:
    print("\n===== EMPLOYEE MANAGEMENT =====")
    print("1. Add Employee")
    print("2. Show Employees")
    print("3. Search Employee")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_employee()
    elif choice == "2":
        show_employees()
    elif choice == "3":
        search_employee()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")