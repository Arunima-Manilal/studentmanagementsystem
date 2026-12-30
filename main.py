
students = []

def addstudent():
    print("Enter the student details")
    sid = input("Enter student ID: ")
    name = input("Enter student name: ")
    age = input("Enter student age: ")
    course = input("Enter student course: ")

    student = [sid, name, age, course]
    students.append(student)
    print("Student added successfully")

def viewstudent():
    if len(students) == 0:
        print("No student details found")
    else:
        for i in students:
            print("Student ID:", i[0])
            print("Name:", i[1])
            print("Age:", i[2])
            print("Course:", i[3])
            print("----------------")

def searchstudent():
    sid = input("Enter student ID to search: ")

    for i in students:
        if i[0] == sid:
            print("Student found")
            print("Student ID:", i[0])
            print("Name:", i[1])
            print("Age:", i[2])
            print("Course:", i[3])
            return

    print("Student not found")

def updatestudent():
    sid = input("Enter student ID to update: ")

    for i in students:
        if i[0] == sid:
            i[1] = input("Enter new name: ")
            i[2] = input("Enter new age: ")
            i[3] = input("Enter new course: ")
            print("Student details updated successfully")
            return

    print("Student not found")

def deletestudent():
    sid = input("Enter student ID to delete: ")

    for i in students:
        if i[0] == sid:
            students.remove(i)
            print("Student deleted successfully")
            return

    print("Student not found")


while True:
    print("\nStudent Management System")
    print("1. Add student")
    print("2. View student")
    print("3. Search student")
    print("4. Update student")
    print("5. Delete student")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        addstudent()
    elif choice == 2:
        viewstudent()
    elif choice == 3:
        searchstudent()
    elif choice == 4:
        updatestudent()
    elif choice == 5:
        deletestudent()
    elif choice == 6:
        print("Exit")
        break
    else:
        print("Invalid choice")
