import Database

from student import (
    add_new_student,
    show_students,
    remove_student,
    search_students,
    update_student_info
)


def menu():
    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            add_new_student()

        elif choice == "2":
            show_students()

        elif choice == "3":
            search_students()

        elif choice == "4":
            update_student_info()

        elif choice == "5":
            remove_student()

        elif choice == "6":
            print("Goodbye!")
            break

        else:
            print("Invalid choice. Please try again.")


# Create database and table
Database.create_Database()

# Start program
menu()