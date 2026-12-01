# =====================================================
# DAY 8 - STUDENT RECORDS MANAGEMENT SYSTEM
# Python Dictionaries, Functions, JSON and File Handling
# =====================================================

import json
import os

FILE_NAME = "students.json"


# 1. LOAD STUDENT RECORDS
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Error reading student records.")
            return {}

    return {}


# 2. SAVE STUDENT RECORDS
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# 3. ADD STUDENT
def add_student(students):
    print("\n===== ADD STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id in students:
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()
    age = input("Enter Student Age: ").strip()
    course = input("Enter Course: ").strip()

    if not name or not age or not course:
        print("All fields are required!")
        return

    if not age.isdigit() or int(age) <= 0:
        print("Please enter a valid age!")
        return

    students[student_id] = {
        "name": name,
        "age": int(age),
        "course": course
    }

    save_students(students)

    print("Student added successfully!")


# 4. VIEW ALL STUDENTS
def view_students(students):
    print("\n===== STUDENT RECORDS =====")

    if not students:
        print("No student records found.")
        return

    for student_id, details in students.items():
        print("\nStudent ID:", student_id)
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Course:", details["course"])
        print("------------------------")


# 5. SEARCH STUDENT
def search_student(students):
    print("\n===== SEARCH STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id in students:
        details = students[student_id]

        print("\nStudent Found!")
        print("Name:", details["name"])
        print("Age:", details["age"])
        print("Course:", details["course"])

    else:
        print("Student not found!")


# 6. UPDATE STUDENT
def update_student(students):
    print("\n===== UPDATE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    print("Leave a field empty to keep its current value.")

    details = students[student_id]

    name = input("New Name: ").strip()
    age = input("New Age: ").strip()
    course = input("New Course: ").strip()

    if name:
        details["name"] = name

    if age:
        if not age.isdigit() or int(age) <= 0:
            print("Invalid age. Update cancelled.")
            return
        details["age"] = int(age)

    if course:
        details["course"] = course

    save_students(students)

    print("Student updated successfully!")


# 7. DELETE STUDENT
def delete_student(students):
    print("\n===== DELETE STUDENT =====")

    student_id = input("Enter Student ID: ").strip()

    if student_id in students:
        del students[student_id]

        save_students(students)

        print("Student deleted successfully!")

    else:
        print("Student not found!")


# 8. COUNT STUDENTS
def count_students(students):
    print("\n===== TOTAL STUDENTS =====")
    print("Total Students:", len(students))


# 9. MAIN MENU
def main():

    students = load_students()

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Count Students")
        print("7. Exit")

        print("================================")

        choice = input("Enter your choice (1-7): ").strip()

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            count_students(students)

        elif choice == "7":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


# 10. PROGRAM ENTRY POINT
if __name__ == "__main__":
    main()