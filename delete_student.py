# Ask which student to delete
# Remove that student

import sqlite3
from search_student import take_student_name

def delete_student_record(student_name):
    """It delete the given student record."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        DELETE FROM students
        WHERE name = ?               
    """, (student_name,))
    
    conn.commit()
    conn.close()

def delete_student():
    """It takes the student name and delete that record."""
    student_name = take_student_name()
    
    delete_student_record(student_name)
    
    print("\nRecord has been deleted.")
    
if __name__ == "__main__":
    delete_student()