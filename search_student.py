# It asks for the student name.
# Then it display the matching records.

import sqlite3

def take_student_name():
    """It takes the student's name and returns it."""
    student_name = input("\nEnter student name: ")
    
    return student_name  

def select_student_record(student_name):
    """It query the student record and returns the record."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT *
        FROM students
        WHERE name = ?
    """, (student_name,))
    
    record = cursor.fetchall()
    
    conn.close()
    
    return record

def display_the_student_record(student_record):
    """It takes the student record and displays it."""
    print(student_record)
    
def search_student():
    """It takes the student name, query the record and prints it."""
    student_name = take_student_name()
    
    student_record = select_student_record(student_name)
    
    display_the_student_record(student_record)
    
if __name__ == "__main__":
    search_student()