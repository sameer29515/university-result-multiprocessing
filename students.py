"""Sample data and helpers shared by all examples."""
import time

STUDENTS = [
    {"roll": 101, "name": "Ayesha", "marks": [88, 92, 85]},
    {"roll": 102, "name": "Bilal", "marks": [72, 65, 70]},
    {"roll": 103, "name": "Hamza", "marks": [55, 48, 60]},
    {"roll": 104, "name": "Fatima", "marks": [95, 90, 93]},
    {"roll": 105, "name": "Usman", "marks": [40, 35, 45]},
]


def grade(percentage):
    for minimum, letter in ((80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if percentage >= minimum:
            return letter
    return "F"


def make_result(student):
    """Simulate checking papers and return the student's result."""
    time.sleep(0.3)
    percentage = sum(student["marks"]) / len(student["marks"])
    return {"roll": student["roll"], "name": student["name"],
            "percentage": round(percentage, 1), "grade": grade(percentage)}
