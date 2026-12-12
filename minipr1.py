import csv
import os

FILE_NAME = "students.csv"
students = {}

# Load existing records if the sheet already exists
if os.path.exists(FILE_NAME):
    file = open(FILE_NAME, "r", newline="")
    for row in csv.reader(file):
        if len(row) == 4 and row[0] != "ID":
            students[row[0]] = [row[1], row[2], row[3]]
    file.close()

while True:
    print("\n=== Student Management System ===")
    print("1. Add Student")
    print("2. Update Student")
    print("3. View Students")
    print("4. Delete Student")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    # 1. ADD STUDENT
    if choice == "1":
        student_id = input("Enter Student ID: ")
        if student_id in students:
            print("A student with this ID already exists.")
        else:
            name = input("Enter Name: ")
            student_class = input("Enter Class: ")
            marks = input("Enter Marks: ")
            students[student_id] = [name, student_class, marks]
            print("Student added!")

    # 2. UPDATE STUDENT
    elif choice == "2":
        student_id = input("Enter Student ID to update: ")
        if student_id in students:
            current = students[student_id]
            new_name = input("Enter new Name (" + current[0] + "): ")
            if new_name != "":
                current[0] = new_name

            new_class = input("Enter new Class (" + current[1] + "): ")
            if new_class != "":
                current[1] = new_class

            new_marks = input("Enter new Marks (" + current[2] + "): ")
            if new_marks != "":
                current[2] = new_marks
            print("Student updated!")
        else:
            print("Student ID not found.")

    # 3. VIEW STUDENTS
    elif choice == "3":
        print("\n--- Student Records ---")
        if len(students) == 0:
            print("No records found.")
        else:
            for sid in students:
                d = students[sid]
                print("ID:", sid, "| Name:", d[0], "| Class:", d[1], "| Marks:", d[2])
        os.startfile(FILE_NAME)

    # 4. DELETE STUDENT
    elif choice == "4":
        student_id = input("Enter Student ID to delete: ")
        if student_id in students:
            del students[student_id]
            print("Student deleted!")
        else:
            print("Student ID not found.")

    # 5. EXIT
    elif choice == "5":
        print("Exiting...")
        break

    else:
        print("Invalid choice. Please enter 1-5.")
        continue


    file = open(FILE_NAME, "w", newline="")
    writer = csv.writer(file)
    writer.writerow(["ID", "Name", "Class", "Marks"])
    for sid in students:
        writer.writerow([sid, students[sid][0], students[sid][1], students[sid][2]])
    file.close()
