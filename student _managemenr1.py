# Store all student records
students = []


# 1. Calculate Total, Percentage and Result
def calculate_result(student):

    total = (
        student["subject1"]
        + student["subject2"]
        + student["subject3"]
    )

    percentage = (total / 300) * 100

    if percentage >= 35:
        result = "Pass"
    else:
        result = "Fail"

    return total, percentage, result


# 2. Add Student
def add_student():

    print("\n----- ADD STUDENT -----")

    roll_no = input("Enter Roll Number: ").strip()

    # Check duplicate roll number
    for student in students:

        if student["roll_no"] == roll_no:
            print("Roll Number Already Exists!")
            return

    name = input("Enter Student Name: ").strip()

    if not roll_no or not name:
        print("Name and Roll Number cannot be empty!")
        return

    # Enter subject marks
    try:

        subject1 = int(input("Enter Subject 1 Marks: "))
        subject2 = int(input("Enter Subject 2 Marks: "))
        subject3 = int(input("Enter Subject 3 Marks: "))

        marks = [subject1, subject2, subject3]

        # Validate marks
        if any(mark < 0 or mark > 100 for mark in marks):
            print("Marks must be between 0 and 100!")
            return

    except ValueError:

        print("Please enter numbers only!")
        return

    # Create student dictionary
    student = {

        "roll_no": roll_no,
        "name": name,
        "subject1": subject1,
        "subject2": subject2,
        "subject3": subject3
    }

    students.append(student)

    print("\nStudent Added Successfully!")

    save_students()


# 3. View All Students
def view_students():

    print("\n----- ALL STUDENTS -----")

    if len(students) == 0:

        print("No Student Records Found!")

    else:

        for student in students:

            total, percentage, result = calculate_result(student)

            print("\n----------------------")

            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])

            print("Subject 1:", student["subject1"])
            print("Subject 2:", student["subject2"])
            print("Subject 3:", student["subject3"])

            print("Total Marks:", total)
            print("Percentage:", round(percentage, 2))
            print("Result:", result)


# 4. Search Student
def search_student():

    print("\n----- SEARCH STUDENT -----")

    roll = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_no"] == roll:

            print("\nStudent Found!")

            print("Roll Number:", student["roll_no"])
            print("Name:", student["name"])

            return

    print("Student Not Found!")


# 5. Generate Student Report
def student_report():

    print("\n----- STUDENT REPORT -----")

    roll = input("Enter Roll Number: ").strip()

    for student in students:

        if student["roll_no"] == roll:

            total, percentage, result = calculate_result(student)

            print("\n===== STUDENT REPORT =====")

            print("Student Name:", student["name"])
            print("Roll Number:", student["roll_no"])

            print("Subject 1 Marks:", student["subject1"])
            print("Subject 2 Marks:", student["subject2"])
            print("Subject 3 Marks:", student["subject3"])

            print("Total Marks:", total)
            print("Percentage:", round(percentage, 2))
            print("Final Result:", result)

            print("==========================")

            return

    print("Student Not Found!")


# 6. Save Student Records
def save_students():

    with open("students.csv", "w", newline="") as file:

        fieldnames = [
            "roll_no",
            "name",
            "subject1",
            "subject2",
            "subject3"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        writer.writerows(students)

    print("Records Saved Successfully!")


# 7. Load Student Records
def load_students():

    try:

        with open("students.csv", "r", newline="") as file:

            reader = csv.DictReader(file)

            for row in reader:

                row["subject1"] = int(row["subject1"])
                row["subject2"] = int(row["subject2"])
                row["subject3"] = int(row["subject3"])

                students.append(row)

    except FileNotFoundError:

        print("No Previous Records Found. Starting New Project.")

    except (ValueError, KeyError):

        print("Some saved records could not be loaded.")


# 8. Main Menu
def main():

    load_students()

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student")
        print("4. Generate Student Report")
        print("5. Exit")

        print("================================")

        choice = input("Enter Your Choice: ")

        if choice == "1":

            add_student()

        elif choice == "2":

            view_students()

        elif choice == "3":

            search_student()

        elif choice == "4":

            student_report()

        elif choice == "5":

            save_students()

            print("\nThank You for Using Student Management System!")

            break

        else:

            print("Invalid Choice! Please Try Again.")