# student_management_system/management_system.py

import json
from typing import Dict
from student import Student


class StudentManagementSystem:

    def __init__(self):
        """Initialize the system with an empty dictionary of students."""
        self.students: Dict[str, Student] = {}

    def validate_grade(self, subject: str, grade: int) -> bool:
        """Check the subject name and grade."""

        if not isinstance(subject, str) or not subject.strip():
            print("Invalid subject name")
            return False

        if type(grade) is not int or not 0 <= grade <= 100:
            print("Invalid grade")
            return False

        return True

    def validate_student(self, name: str, grades: Dict[str, int]) -> bool:
        """Check the student's name and grades before adding or loading."""

        if not isinstance(name, str) or not name.strip():
            print("Invalid student name")
            return False

        if not isinstance(grades, dict):
            print("Invalid grade format")
            return False

        for subject, grade in grades.items():
            if not self.validate_grade(subject, grade):
                return False

        return True

    def add_student(self, name: str, grades: Dict[str, int]) -> bool:
        """Add a new student to the system."""

        if not self.validate_student(name, grades):
            return False

        if name in self.students:
            print("This student already exists")
            return False

        self.students[name] = Student(name, grades)
        print("Student added successfully")
        return True

    def update_grade(self, name: str, subject: str, grade: int) -> bool:
        """Add or update a specific student's grade for a given subject."""

        if not isinstance(name, str) or name not in self.students:
            print("Student not found")
            return False

        if not self.validate_grade(subject, grade):
            return False

        student = self.students[name]
        student.add_grade(subject, grade)

        print("Grade updated successfully")
        return True

    def delete_student(self, name: str) -> bool:
        """Delete a student from the system."""

        if name not in self.students:
            print("Student not found")
            return False

        self.students.pop(name)

        print("Student deleted successfully")
        return True

    def display_records(self) -> None:
        """Display student records and average grades."""

        if not self.students:
            print("No students found")
            return

        print("Student records with their grades")

        for name, student in self.students.items():
            print(f"\nStudent: {name}")
            for subject, grade in student.grades.items():
                print(f"{subject}: {grade}")

            average = student.get_average_grade()
            print(f"{name}'s average is {average:.2f}")

    def save_to_file(self, filename: str = "students.json") -> bool:
        """Save all students to a JSON file."""
        data = []
        for student in self.students.values():
            data.append(student.to_dict())

        try:
            with open(filename, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)
        except OSError:
            print("Failed to save data")
            return False

        print("Data saved successfully")
        return True

    def load_from_file(self, filename: str = "students.json") -> bool:
        """Load student data from a JSON file."""

        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)
        except FileNotFoundError:
            print("File does not exist")
            return False
        except OSError:
            print("Failed to load data")
            return False

        if not isinstance(data, list):
            print("Expected a list of student records")
            return False

        students = {}
        for record in data:
            if not isinstance(record, dict):
                print("Invalid student record")
                return False

            name = record.get("name")
            grades = record.get("grades")
            if not self.validate_student(name, grades):
                return False

            if name in students:
                print("Duplicate student in file")
                return False

            student = Student.from_dict(record)
            students[student.name] = student

        self.students = students
        print("Data loaded successfully")
        return True
