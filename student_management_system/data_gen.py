import json
import random
from typing import Dict, Any, List


def generate_sample_data() -> List[Dict[str, Any]]:
    """
    Generate a sample list of students with a random number of subjects and grades.

    Returns:
        list: A list of dictionaries containing student names and grades.
    """
    student_names = ["Charlie", "David", "Eva", "Frank", "Grace", "Hannah"]
    subjects = ["Math", "English", "Science", "History", "Art"]
    students = []

    for name in student_names:
        number_of_subjects = random.randint(2, len(subjects))  # Random number of subjects
        selected_subjects = random.sample(subjects, number_of_subjects)
        grades = {subject: random.randint(50, 100) for subject in selected_subjects}
        students.append({"name": name, "grades": grades})

    return students


if __name__ == "__main__":
    # Fix random seed for reproducibility
    random.seed(0)
    students = generate_sample_data()
    with open("students.json", "w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)
