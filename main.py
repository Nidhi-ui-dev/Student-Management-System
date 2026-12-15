import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# Storage - Creates storage before anything else happens.
students = []


# Function to add student - Defines what each feature should do.
def add_student():
    name = input("Enter student name: ")
    marks = int(input("Enter student marks: "))

    python = int(input("Enter Python marks: "))
    maths = int(input("Enter Maths marks: "))
    science = int(input("Enter Science marks: "))

    student = {
        "name": name,
        "marks": marks,
        "python": python,
        "maths": maths,
        "science": science
    }

    students.append(student)
    save_students()

    print("Student added successfully!")


# View student function
def view_students():
    for student in students:
        print(student)


# Search for a Student
def search_student():
    name = input("Enter student name to search: ")

    for student in students:
        if student["name"] == name:
            print(student)
            return

    print("Student not found")


# Function to calculate results
def calculate_result():
    name = input("Enter student name: ")

    for student in students:
        if student["name"] == name:

            total = student["python"] + student["maths"] + student["science"]

            average = total / 3

            if average >= 90:
                grade = "A"
            elif average >= 75:
                grade = "B"
            elif average >= 60:
                grade = "C"
            else:
                grade = "D"

            print("Total:", total)
            print("Average:", average)
            print("Grade:", grade)

            return

    print("Student not found")


# Update function
def update_student():
    name = input("Enter student name: ")

    for student in students:
        if student["name"] == name:

            student["python"] = int(input("Enter new Python marks: "))
            student["maths"] = int(input("Enter new Maths marks: "))
            student["science"] = int(input("Enter new Science marks: "))

            print("Student updated successfully!")

            save_students()
            return

    print("Student not found")


# Create the delete function
def delete_student():
    name = input("Enter student name to delete: ")

    for student in students:
        if student["name"] == name:
            students.remove(student)

            print("Student deleted successfully!")

            save_students()
            return

    print("Student not found")


# The analysis function
def analyse_students():

    if len(students) == 0:
        print("No student records available")
        return

    data = pd.DataFrame(students)

    print("\nCLASS PERFORMANCE ANALYSIS")

    for subject in ["python", "maths", "science"]:

        marks = data[subject]

        print("\nSubject:", subject)
        print("Average:", np.mean(marks))
        print("Highest:", np.max(marks))
        print("Lowest:", np.min(marks))


# 2. Create the visualization function
def visualize_students():

    if len(students) == 0:
        print("No student records available")
        return

    subjects = ["python", "maths", "science"]

    averages = []

    for subject in subjects:
        marks = []

        for student in students:
            marks.append(student[subject])

        averages.append(sum(marks) / len(marks))

    plt.bar(subjects, averages)

    plt.title("Average Student Marks")
    plt.xlabel("Subjects")
    plt.ylabel("Average Marks")

    plt.show()


# Function to save student records
def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file)

    print("Student records saved successfully!")


# Load Students function
def load_students():
    global students

    try:
        with open("students.json", "r") as file:
            students = json.load(file)

    except FileNotFoundError:
        students = []


# Load previously saved records before starting the program
load_students()


# Main menu - Controls which function runs when the user selects a particular choice.
while True:
    print("\nSTUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Calculate Result")
    print("5. Update Student")
    print("6. Delete Student")
    print("7. Analyse Student Performance")
    print("8. Visualize Student Performance")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        view_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        calculate_result()

    elif choice == "5":
        update_student()

    elif choice == "6":
        delete_student()

    elif choice == "7":
        analyse_students()

    elif choice == "8":
        visualize_students()

    elif choice == "9":
        save_students()
        print("Thank you!")
        break

    else:
        print("Invalid choice")
