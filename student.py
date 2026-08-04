students = []


def calculate_grade(marks):
    """Calculate grade based on marks."""

    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"


def add_student():
    """Add a new student."""

    print("\n===== Add Student =====")

    try:
        student_id = int(input("Enter Student ID: "))

        # Check whether the ID already exists
        for student in students:
            if student["id"] == student_id:
                print("A student with this ID already exists.")
                return

        name = input("Enter Student Name: ").strip()

        if name == "":
            print("Student name cannot be empty.")
            return

        age = int(input("Enter Age: "))

        if age <= 0:
            print("Age must be greater than 0.")
            return

        course = input("Enter Course: ").strip()

        if course == "":
            print("Course cannot be empty.")
            return

        marks = float(input("Enter Marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return

        grade = calculate_grade(marks)

        student = {
            "id": student_id,
            "name": name,
            "age": age,
            "course": course,
            "marks": marks,
            "grade": grade
        }

        students.append(student)

        print("Student added successfully!")

    except ValueError:
        print("Invalid input. Please enter the correct data type.")


def view_students():
    """Display all students."""

    print("\n===== All Students =====")

    if not students:
        print("No students found.")
        return

    for student in students:
        print("----------------------------")
        print("Student ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Course:", student["course"])
        print("Marks:", student["marks"])
        print("Grade:", student["grade"])


def search_student():
    """Search for a student by ID."""

    print("\n===== Search Student =====")

    try:
        student_id = int(input("Enter Student ID: "))

        for student in students:
            if student["id"] == student_id:
                print("\nStudent Found!")
                print("----------------------------")
                print("Student ID:", student["id"])
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Course:", student["course"])
                print("Marks:", student["marks"])
                print("Grade:", student["grade"])
                return

        print("Student not found.")

    except ValueError:
        print("Student ID must be a number.")


def update_student():
    """Update student information."""

    print("\n===== Update Student =====")

    try:
        student_id = int(input("Enter Student ID to update: "))

        for student in students:

            if student["id"] == student_id:

                print("\nCurrent Student Information:")
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Course:", student["course"])
                print("Marks:", student["marks"])

                new_name = input("Enter New Name: ").strip()

                if new_name == "":
                    print("Name cannot be empty.")
                    return

                new_age = int(input("Enter New Age: "))

                if new_age <= 0:
                    print("Age must be greater than 0.")
                    return

                new_course = input("Enter New Course: ").strip()

                if new_course == "":
                    print("Course cannot be empty.")
                    return

                new_marks = float(input("Enter New Marks (0-100): "))

                if new_marks < 0 or new_marks > 100:
                    print("Marks must be between 0 and 100.")
                    return

                student["name"] = new_name
                student["age"] = new_age
                student["course"] = new_course
                student["marks"] = new_marks
                student["grade"] = calculate_grade(new_marks)

                print("Student information updated successfully!")
                return

        print("Student not found.")

    except ValueError:
        print("Invalid input. Please enter the correct data type.")


def delete_student():
    """Delete a student by ID."""

    print("\n===== Delete Student =====")

    try:
        student_id = int(input("Enter Student ID to delete: "))

        for student in students:

            if student["id"] == student_id:

                students.remove(student)

                print("Student deleted successfully!")
                return

        print("Student not found.")

    except ValueError:
        print("Student ID must be a number.")


def main():
    """Main menu of the Student Management System."""

    while True:

        print("\n====================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("====================================")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Update Student Information")
        print("5. Delete Student")
        print("6. Exit")
        print("====================================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            update_student()

        elif choice == "5":
            delete_student()

        elif choice == "6":
            print("Thank you for using Student Management System!")
            break

        else:
            print("Invalid choice. Please select a number from 1 to 6.")


# Start the program
main()