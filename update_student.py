# Ask which student to update.
# Modify their details.

from search_student import take_student_name
from add_student import take_user_input
import sqlite3

def update_student_record(student_name, student_details):
    """It updates the given student record with the new details."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        UPDATE students
        SET 
            name = ?,
            age = ?,
            course = ?,
            marks = ?
        WHERE name = ?               
    """, (student_details["name"], student_details["age"], student_details["course"], student_details["marks"], student_name))
    
    conn.commit()
    conn.close()

def update_student():
    """It takes the student name, takes the details to update and update it into the database."""
    student_name = take_student_name()
    
    student_details = take_user_input()
    
    update_student_record(student_name, student_details)
    
    print("\nRecords updated")
    
if __name__ == "__main__":
    update_student()
    

    
    