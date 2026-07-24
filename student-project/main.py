# Student Management System

students = [
    {"name":"yaswanth","roll_no":101,"department":"cse","age":19,"mobile_number":"7416351529","marks":90},
    {"name":"abhi","roll_no":102,"department":"eee","age":19,"mobile_number":"4416351529","marks":60},
    {"name":"guna","roll_no":103,"department":"ece","age":19,"mobile_number":"5416351529","marks":80},
    {"name":"rama","roll_no":104,"department":"cse","age":19,"mobile_number":"6416351529","marks":70},
    {"name":"lashmana","roll_no":105,"department":"ece","age":19,"mobile_number":"3416351529","marks":89}
]

# Display all students
def display_students():
    print("\n All Students:")
    for student in students:
        print(student)

# Search student by name
def search_student():
    name = input("Enter student name: ")
    found = False

    for student in students:
        if student["name"].lower() == name.lower():
            print("\n Student Found:")
            print(student)
            found = True

    if not found:
        print("\n Student not found")

# Assign grades
def assign_grades():
    for student in students:
        if student["marks"] < 40:
            student["grade"] = "Fail"
        elif student["marks"] <= 60:
            student["grade"] = "C"
        elif student["marks"] <= 80:
            student["grade"] = "B"
        else:
            student["grade"] = "A"
    print("\n Grades assigned successfully!")

# Filter students by department
def filter_department():
    dept = input("Enter department: ")
    print("\n from", dept)

    for student in students:
        if student["department"].lower() == dept.lower():
            print(student)

# Show top students
def top_students():
    print("\n Top Students (Marks > 80):")
    for student in students:
        if student["marks"] > 80:
            print(student)

# Add new student
def add_student():
    name = input("Enter name: ")
    roll = int(input("Enter roll number: "))
    dept = input("Enter department: ")
    age = int(input("Enter age: "))
    mobile = input("Enter mobile number: ")
    marks = int(input("Enter marks: "))

    new_student = {
        "name": name,
        "roll_no": roll,
        "department": dept,
        "age": age,
        "mobile_number": mobile,
        "marks": marks
    }

    students.append(new_student)
    print("\n Student added successfully!")

# Main menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. View All Students")
    print("2. Search Student")
    print("3. Assign Grades")
    print("4. Filter by Department")
    print("5. Show Top Students")
    print("6. Add New Student")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        display_students()
    elif choice == "2":
        search_student()
    elif choice == "3":
        assign_grades()
    elif choice == "4":
        filter_department()
    elif choice == "5":
        top_students()
    elif choice == "6":
        add_student()
    elif choice == "7":
        print("Exiting program...")
        break
    else:
        print("Invalid choice. Try again.")