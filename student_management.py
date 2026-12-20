
import os

FILE_NAME = "students.txt"


def load_students():
    students = []

    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                data = line.strip().split("|")

                if len(data) == 3:
                    name = data[0]
                    roll = data[1]
                    marks = [float(m) for m in data[2].split(",")]
                    students.append({
                        "name": name,
                        "roll": roll,
                        "marks": marks
                    })

    return students


def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            marks = ",".join(map(str, student["marks"]))
            file.write(
                student["name"] + "|" +
                student["roll"] + "|" +
                marks + "\n"
            )


def add_student(students):
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    for student in students:
        if student["roll"] == roll:
            print("Roll number already exists!")
            return

    try:
        marks = input("Enter marks separated by commas: ")
        marks_list = [float(m) for m in marks.split(",")]

        students.append({
            "name": name,
            "roll": roll,
            "marks": marks_list
        })

        save_students(students)
        print("Student added successfully!")

    except ValueError:
        print("Invalid marks! Please enter numbers.")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("\nName:", student["name"])
        print("Roll Number:", student["roll"])
        print("Marks:", student["marks"])


def search_student(students):
    roll = input("Enter roll number to search: ")

    for student in students:
        if student["roll"] == roll:
            print("Name:", student["name"])
            print("Roll Number:", student["roll"])
            print("Marks:", student["marks"])
            return

    print("Student not found.")


def calculate_average(students):
    roll = input("Enter roll number: ")

    for student in students:
        if student["roll"] == roll:
            average = sum(student["marks"]) / len(student["marks"])
            print("Average Marks:", average)
            return

    print("Student not found.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search by Roll Number")
        print("4. Calculate Average Marks")
        print("5. Exit")

        try:
            choice = int(input("Enter your choice: "))

            if choice == 1:
                add_student(students)

            elif choice == 2:
                view_students(students)

            elif choice == 3:
                search_student(students)

            elif choice == 4:
                calculate_average(students)

            elif choice == 5:
                print("Exiting Student Management System.")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Please enter a valid number.")


main()
