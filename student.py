# Student Management System using Python Fundamentals

# List to store students
students = []

# Set to store unique student names
student_names = set()

# Function to add student
def add_student():
    name = input("Enter Student Name: ")
    marks = int(input("Enter Marks: "))

    # Dictionary to store student details
    student = {"name": name, "marks": marks}

    students.append(student)
    student_names.add(name)

    print("Student added successfully")

# Function to display students
def display_students():
    if len(students) == 0:
        print("No students available")
    else:
        print("\nStudent Records")
        for s in students:
            print("Name:", s["name"], "Marks:", s["marks"])

# Function to search student
def search_student():
    name = input("Enter name to search: ")

    for s in students:
        if s["name"] == name:
            print("Student Found")
            print("Name:", s["name"], "Marks:", s["marks"])
            return

    print("Student not found")

# Function using tuple
def student_summary():
    total = 0

    for s in students:
        total = total + s["marks"]

    if len(students) > 0:
        average = total / len(students)

        # Tuple example
        summary = (len(students), total, average)

        print("\nSummary (Tuple Data)")
        print("Total Students:", summary[0])
        print("Total Marks:", summary[1])
        print("Average Marks:", summary[2])

# Recursion example
def factorial(n):
    if n == 1:
        return 1
    else:
        return n * factorial(n-1)

# Main menu loop
while True:

    print("\n--- Student Management System ---")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Show Summary (Tuple)")
    print("5. Factorial using Recursion")
    print("6. Show Unique Names (Set)")
    print("7. Exit")

    choice = int(input("Enter choice: "))

    # Decision making
    if choice == 1:
        add_student()

    elif choice == 2:
        display_students()

    elif choice == 3:
        search_student()

    elif choice == 4:
        student_summary()

    elif choice == 5:
        num = int(input("Enter number: "))
        print("Factorial =", factorial(num))

    elif choice == 6:
        print("Unique Student Names:", student_names)

    elif choice == 7:
        print("Program Ended")
        break

    else:
        print("Invalid choice")