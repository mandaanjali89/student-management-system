import csv
import os

FILE_NAME = "students.csv"


def create_file():
    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["id", "name", "age", "course", "marks"])


def show_menu():
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Show Average Marks")
    print("7. Rank Students")
    print("8. Exit")


def add_student():
    student_id = input("Enter Student ID: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == student_id:
                print("Student ID already exists!")
                return

    name = input("Enter Student Name: ")
    age = input("Enter Age: ")
    course = input("Enter Course: ")

    try:
        marks = int(input("Enter Marks: "))
        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Marks must be a number.")
        return

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([student_id, name, age, course, marks])

    print("Student added successfully!")


def view_students():
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        print("\nID | Name | Age | Course | Marks")
        print("-" * 40)

        found = False

        for row in reader:
            print(f"{row[0]} | {row[1]} | {row[2]} | {row[3]} | {row[4]}")
            found = True

        if not found:
            print("No students found.")


def search_student():
    search_id = input("Enter Student ID to search: ")

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            if row[0] == search_id:
                print("\nStudent Found!")
                print(f"ID     : {row[0]}")
                print(f"Name   : {row[1]}")
                print(f"Age    : {row[2]}")
                print(f"Course : {row[3]}")
                print(f"Marks  : {row[4]}")
                return

        print("Student not found.")


def update_student():
    student_id = input("Enter Student ID to update: ")
    students = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            if row[0] == student_id:
                print("Student Found!")

                row[1] = input("Enter New Name: ")
                row[2] = input("Enter New Age: ")
                row[3] = input("Enter New Course: ")

                try:
                    marks = int(input("Enter New Marks: "))
                    if marks < 0 or marks > 100:
                        print("Marks must be between 0 and 100.")
                        return
                    row[4] = marks
                except ValueError:
                    print("Marks must be a number.")
                    return

                found = True

            students.append(row)

    if found:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(students)

        print("Student updated successfully!")
    else:
        print("Student not found.")


def delete_student():
    student_id = input("Enter Student ID to delete: ")
    students = []
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        header = next(reader)

        for row in reader:
            if row[0] == student_id:
                found = True
            else:
                students.append(row)

    if found:
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(header)
            writer.writerows(students)

        print("Student deleted successfully!")
    else:
        print("Student not found.")


def show_average_marks():
    total = 0
    count = 0

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            total += int(row[4])
            count += 1

    if count == 0:
        print("No students found.")
    else:
        average = total / count
        print(f"Average Marks: {average:.2f}")


def rank_students():
    students = []

    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            students.append(row)

    if len(students) == 0:
        print("No students found.")
        return

    students.sort(key=lambda x: int(x[4]), reverse=True)

    print("\n===== Student Rankings =====")
    print("Rank | ID | Name | Marks")
    print("-" * 30)

    for rank, student in enumerate(students, start=1):
        print(f"{rank} | {student[0]} | {student[1]} | {student[4]}")


create_file()

while True:
    show_menu()
    choice = input("Enter your choice: ")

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
        show_average_marks()
    elif choice == "7":
        rank_students()
    elif choice == "8":
        print("Thank you! Exiting...")
        break
    else:
        print("Invalid choice. Please try again.")