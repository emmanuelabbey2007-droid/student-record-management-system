import json
def load_students():
    try:
        with open("students.json","r") as file:
            students = json.load(file)
            return students


    except FileNotFoundError:
        return[]

#To test the function
students = load_students()
print(students)



#To save student records
def save_students(students):
    with open("students.json", "w") as file:
        json.dump(students, file, indent = 4)


#Create the Add Student Function
def add_student(students):
    student_id = input("Enter student ID:")
    name = input("Enter student name:")
    department = input("Enter department:")

    student = {
        "student_id":student_id,
        "name":name,
        "department":department

    }

    students.append(student)
    save_students(students)


    print("Student added successfully!")



#To view students function
def view_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print("----------------")
        print("Student ID:", student["student_id"])
        print("Name:", student["name"])
        print("Department:", student["department"])



#Search students function
def search_student(students):
    student_id = input("Enter student ID to search:")

    for student in students:
        if student["student_id"] == student_id:
            print("Student found!")
            print("Name:", student["name"])
            print("Department:", student["department"])
            return

    print("Student not found.")



#Update student  function
def update_student(students):
    student_id = input("Enter student ID to update:")

    for student in students:
        if student["student_id"] == student_id:
            student["name"] = input("Enter new name:")
            student["department"] = input("Enter new department:")

            save_students(students)
            print("Student record updated successfully!")
            return

    print("Student not found.")



#Delete student function
def delete_student(students):
    student_id = input("Enter student ID to delete:")

    for student in students:
        if student["student_id"] == student_id:
            students.remove(student)
            save_students(students)

            print("Student deleted successfully!")
            return

    print("Student not found.")



#Main Menu
def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM ====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice:")

        if choice == "1":
            add_student(students)


        elif choice == "2":
            view_students(students)


        elif choice == "3":
            search_student(students)

        elif choice == "4":
            update_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("Exiting Student Management System.")
            break

        else:
            print("Invalid Choice. Try again.")


main()
        

        
