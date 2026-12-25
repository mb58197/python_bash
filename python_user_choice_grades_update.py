# Initialize a dictionary with some sample student names and grades
student_grades = {
    "Alice": "A",
    "Bob": "B",
    "Charlie": "C"
}

while True:
    print("\n--- Student Grades Menu ---")
    print("1. Add a new student and grade")
    print("2. Update an existing student's grade")
    print("3. Print all student grades")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # 1. Add a new student and grade
    if choice == "1":
        name = input("Enter student name: ")
        if name in student_grades:
            print(f"{name} already exists! Use option 2 to update their grade.")
        else:
            grade = input("Enter grade: ")
            student_grades[name] = grade
            print(f"Added {name} with grade {grade}.")

    # 2. Update an existing student's grade
    elif choice == "2":
        name = input("Enter student name to update: ")
        if name in student_grades:
            grade = input("Enter new grade: ")
            student_grades[name] = grade
            print(f"Updated {name}'s grade to {grade}.")
        else:
            print(f"Student '{name}' not found! Use option 1 to add them first.")

    # 3. Print all student grades
    elif choice == "3":
        if len(student_grades) == 0:
            print("No student records found.")
        else:
            print("\n--- All Student Grades ---")
            for name, grade in student_grades.items():
                print(f"{name}: {grade}")

    # 4. Exit the program
    elif choice == "4":
        print("Exiting program. Goodbye!")
        break

    # Handle invalid menu inputs
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
