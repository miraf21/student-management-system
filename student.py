import Database


def add_new_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")

    Database.add_student(name, age, course)

    print("Student added successfully!")


def show_students():
    students = Database.get_students()

    if len(students) == 0:
        print("No students found.")
    else:
        print("\nStudent List:")
        for student in students:
            print(
                f"ID: {student[0]}, Name: {student[1]}, Age: {student[2]}, Course: {student[3]}"
            )


def remove_student():
    student_id = int(input("Enter student ID to delete: "))

    Database.delete_student(student_id)

    print("Student deleted successfully!")
    import Database


def add_new_student():
    name = input("Enter student name: ")
    age = int(input("Enter student age: "))
    course = input("Enter student course: ")

    Database.add_student(name, age, course)

    print("Student added successfully!")



def show_students():
    students = Database.get_students()

    if not students:
        print("No students found.")

    else:
        print("\nStudent List:")

        for student in students:
            print(
                f"ID:{student[0]} | Name:{student[1]} | Age:{student[2]} | Course:{student[3]}"
            )



def remove_student():
    student_id = int(input("Enter student ID: "))

    Database.delete_student(student_id)

    print("Student deleted successfully!")



def search_students():
    name = input("Enter student name to search: ")

    students = search_students(name)

    if not students:
        print("No student found.")

    else:
        for student in students:
            print(
                f"ID:{student[0]} | Name:{student[1]} | Age:{student[2]} | Course:{student[3]}"
            )



def update_student_info():

    student_id = int(input("Enter student ID to update: "))

    name = input("New name: ")
    age = int(input("New age: "))
    course = input("New course: ")

    Database.update_student(student_id, name, age, course)

    print("Student updated successfully!")