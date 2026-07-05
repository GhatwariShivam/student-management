# It asks the user for student details.
# It insert them into the database.

import sqlite3

def take_user_input():
    """It takes the user input - student details and returns the dictionary."""
    print("\nEnter student details:\n")
    name = input("Name: ")
    age = input("Age: ")
    course = input("Course: ")
    marks = input("Marks: ")
    
    return {
        "name": name,
        "age": age,
        "course": course,
        "marks": marks
    }
    
def insert_student_details(dict):
    """It insert the student details into the database."""
    conn = sqlite3.connect("student.db")
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO students (name, age, course, marks)
        VALUES (?, ?, ?, ?)
    """, (dict["name"], dict["age"], dict["course"], dict["marks"]))
    
    conn.commit()
    conn.close()

def add_student():
    """It takes the student details and insert them into database."""
    student_details = take_user_input()
    
    insert_student_details(student_details)
    
    print("\nStudent has been added.")
    
if __name__ == "__main__":
    add_student()