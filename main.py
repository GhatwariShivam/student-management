# It contains the menu.
# It prints the menu and takes user input.
# Then it calls the appropriate function based on the input.

import database
from add_student import add_student
from view_students import view_students
from search_student import search_student
from update_student import update_student
from delete_student import delete_student

def menu():
    """It contains the menu and prints when called."""
    print("\n===== Student Management System =====")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit\n")
    
def main():
    """It contains the program loop and it starts the application and also creates the database and table."""
    database.create_database()
    
    while True:
        menu()
        
        user_choice = input("Enter your choice: ")
        
        if user_choice == "1":
            add_student()
        elif user_choice == "2":
            view_students()
        elif user_choice == "3":
            search_student()
        elif user_choice == "4":
            update_student()
        elif user_choice == "5":
            delete_student()
        elif user_choice == "6":
            break
        else: 
            print("\nInvalid input")

if __name__ == "__main__":
    main()
            