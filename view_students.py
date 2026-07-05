# It retreave all students.
# It prints them in a readable formate.

import sqlite3

def retreave_student_table():
    """It retreave student table and returns it."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT *
        FROM students               
    """)
    
    rows = cursor.fetchall()
    
    conn.close()
    
    return rows

def print_the_student_table(rows):
    """It takes the rows and prints them neatly."""
    for row in rows:
        print(row)
        
def view_students():
    """It retreave and prints the students table."""
    student_table = retreave_student_table()
    
    print("\n\tStudents\n")
    
    print_the_student_table(student_table)
    
    input("\nPress <enter> for main menu...")
    
if __name__ == "__main__":
    view_students()
    
