
# Python & Bash - DevOps Assignment
# Name: Dev Bhati

# Task 1: Grade Checker

def grade_checker():
    print("\n--- Grade Checker ---")

    try:
        score = float(input("Enter your score (0-100): "))

        if score < 0 or score > 100:
            print("Please enter a score between 0 and 100.")
        elif score >= 90:
            print("Your Grade is: A")
        elif score >= 80:
            print("Your Grade is: B")
        elif score >= 70:
            print("Your Grade is: C")
        elif score >= 60:
            print("Your Grade is: D")
        else:
            print("Your Grade is: F")

    except ValueError:
        print("Invalid input! Please enter a number.")


# Task 2: Student Grades Dictionary

students = {
    "Rahul": "A",
    "Priya": "B",
    "Amit": "C"
}


def student_grades():
    while True:
        print("\n--- Student Grades ---")
        print("1. Add New Student")
        print("2. Update Student Grade")
        print("3. Display All Students")
        print("4. Back to Main Menu")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter student name: ")

            if name in students:
                print("Student already exists!")
            else:
                grade = input("Enter student grade: ").upper()
                students[name] = grade
                print("Student added successfully!")

        elif choice == "2":
            name = input("Enter student name: ")

            if name in students:
                grade = input("Enter new grade: ").upper()
                students[name] = grade
                print("Grade updated successfully!")
            else:
                print("Student not found!")

        elif choice == "3":
            print("\nAll Student Grades:")

            for name, grade in students.items():
                print(name, ":", grade)

        elif choice == "4":
            break

        else:
            print("Invalid choice! Try again.")


# Task 3: Write to a File

def write_file():
    print("\n--- Write to File ---")

    content = input("Enter content to write in file: ")

    with open("student_grades.txt", "w") as file:
        file.write(content)

    print("Content written successfully!")


# Task 4: Read from a File

def read_file():
    print("\n--- Read from File ---")

    try:
        with open("student_grades.txt", "r") as file:
            content = file.read()

        print("\nFile Content:")
        print(content)

    except FileNotFoundError:
        print("File not found! Please write to the file first.")


# Main Menu

while True:
    print("\n==============================")
    print(" PYTHON & BASH ASSIGNMENT")
    print("==============================")
    print("1. Grade Checker")
    print("2. Student Grades")
    print("3. Write to a File")
    print("4. Read from a File")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        grade_checker()

    elif choice == "2":
        student_grades()

    elif choice == "3":
        write_file()

    elif choice == "4":
        read_file()

    elif choice == "5":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")
