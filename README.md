# Student Management System (SQLite3 + Python)

A simple command-line Student Management System built with Python and SQLite3 to practice database programming and SQL CRUD operations.

## Features

* Create the database automatically if it doesn't exist.
* Add a new student.
* Search for students by name.
* Update existing student records.
* Delete student records.
* Store data persistently using SQLite3.

## Project Structure

```
student-management-system/
│
├── database.py          # Creates the database and students table
├── add_student.py       # Add new students
├── search_student.py    # Search student records
├── update_student.py    # Update student details
├── delete_student.py    # Delete student records
├── main.py              # Entry point (optional)
├── student.db           # SQLite database (generated automatically)
└── README.md
```

## Technologies Used

* Python 3
* SQLite3
* SQL

## Database Schema

| Column | Type                              |
| ------ | --------------------------------- |
| id     | INTEGER PRIMARY KEY AUTOINCREMENT |
| name   | TEXT                              |
| age    | INTEGER                           |
| course | TEXT                              |
| marks  | INTEGER                           |

## How to Run

1. Clone the repository.
2. Make sure Python 3 is installed.
3. Run `database.py` once (or let your application create the database automatically).
4. Execute the required module:

   * `add_student.py`
   * `search_student.py`
   * `update_student.py`
   * `delete_student.py`

## What I Learned

* Connecting Python with SQLite3
* Creating databases and tables
* SQL CRUD operations
* Parameterized SQL queries
* Database transactions using `commit()`
* Managing database connections with `close()`
* Organizing a small Python project into modules

## Future Improvements

* Menu-driven interface
* Search by ID
* Input validation
* Exception handling
* Better formatted output
* Unit tests
* Logging
* Migration to a client-server database such as MySQL or PostgreSQL

## License

This project is created for learning and practice purposes.
