# Student Management System

A simple command-line Student Management System built with Python and SQLite. The application allows users to add, view, search, update, and delete student records stored in a database.

## Features

* Add new students
* View all students
* Search students by name
* Update student information
* Delete students
* SQLite database storage

## Technologies Used

* Python 3
* SQLite3

## Project Structure

```text
student-management-system/
│
├── app.py
├── student.py
├── Database.py
├── requirements.txt
├── README.md
└── students.db
```

## Installation

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project folder:

```bash
cd student-management-system
```

3. Run the application:

```bash
python app.py
```

## Menu

```text
===== Student Management System =====
1. Add Student
2. View Students
3. Search Student
4. Update Student
5. Delete Student
6. Exit
```

## Example Workflow

### Add Student

```text
Enter student name: John Doe
Enter student age: 21
Enter student course: Computer Science

Student added successfully!
```

### View Students

```text
Student List:
ID: 1 | Name: John Doe | Age: 21 | Course: Computer Science
```

## Database Schema

```sql
CREATE TABLE students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER,
    course TEXT
);
```

## Learning Outcomes

This project demonstrates:

* Python programming fundamentals
* Modular programming
* SQLite database integration
* CRUD operations
* User input handling
* Project organization

## Future Improvements

* Search by student ID
* Input validation
* Export records to CSV
* Graphical User Interface (GUI)
* Unit testing

## Author

Miraf Aron

Built as a Python portfolio project to practice database management and software development fundamentals.
