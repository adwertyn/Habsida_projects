# student_management_system/main.py

import os
from management_system import StudentManagementSystem

def main():
    system = StudentManagementSystem()

    # Load existing data if available
    if os.path.exists("students.json") and not system.load_from_file():
        print("File not found or error loading")
        return False

    # Example operations

    system.add_student("Bob", {"Math": 85, "Science": 90})


    system.add_student("Alice", {"English": 78, "History": 82})

    system.update_grade("Alice", "Math", 92)
    system.update_grade("Bob", "History", 88)

    system.display_records()

    system.delete_student("Bob")

    # Save data
    system.save_to_file()

if __name__ == "__main__":
    main()
