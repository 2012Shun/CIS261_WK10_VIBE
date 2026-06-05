# Shun Womack
# CIS261
# WK10 VIBE Coding

import os

STORAGE_FILE = "student_grades.txt"

class Student:
    def __init__(self, name: str, student_id: str, test1: float, test2: float, test3: float):
        self.name = name.strip()
        self.student_id = student_id.strip()
        self.test1 = test1
        self.test2 = test2
        self.test3 = test3
        self.average = self.calculate_average()
        self.grade = self.calculate_grade()

    def calculate_average(self) -> float:
        return round((self.test1 + self.test2 + self.test3) / 3, 2)

    def calculate_grade(self) -> str:
        if self.average >= 90:
            return "A"
        if self.average >= 80:
            return "B"
        if self.average >= 70:
            return "C"
        if self.average >= 60:
            return "D"
        return "F"

    def to_pipe_record(self) -> str:
        return f"{self.name}|{self.student_id}|{self.test1:.2f}|{self.test2:.2f}|{self.test3:.2f}|{self.average:.2f}|{self.grade}"

    @staticmethod
    def from_pipe_record(record: str):
        parts = record.strip().split("|")
        if len(parts) != 7:
            raise ValueError("Invalid record format")
        name, student_id, test1, test2, test3, _, _ = parts
        return Student(name, student_id, float(test1), float(test2), float(test3))


def load_students(filename: str):
    students = []
    if not os.path.exists(filename):
        print(f"Note: '{filename}' not found, starting with an empty student list.")
        return students

    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                stripped = line.strip()
                if not stripped:
                    continue
                try:
                    student = Student.from_pipe_record(stripped)
                    students.append(student)
                except ValueError:
                    print(f"Skipping invalid line {line_number}: {stripped}")
    except IOError as error:
        print(f"Error loading data from '{filename}': {error}")

    return students


def save_students(filename: str, students):
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(student.to_pipe_record() + "\n")
        print(f"Saved {len(students)} student record(s) to '{filename}'.")
    except IOError as error:
        print(f"Error saving data to '{filename}': {error}")


def prompt_float(prompt_text: str):
    while True:
        value = input(prompt_text).strip()
        if value.upper() == "ESC" or value == "\x1b":
            return None
        try:
            score = float(value)
            if score < 0 or score > 100:
                print("Please enter a score between 0 and 100.")
                continue
            return score
        except ValueError:
            print("Invalid input. Enter a number for the score or type ESC to cancel.")


def add_student(students):
    print("\nAdd New Student Record (type ESC at any prompt to cancel)")
    name = input("Student name: ").strip()
    if name.upper() == "ESC" or name == "\x1b":
        print("Add student canceled.")
        return

    student_id = input("Student ID: ").strip()
    if student_id.upper() == "ESC" or student_id == "\x1b":
        print("Add student canceled.")
        return

    test1 = prompt_float("Test 1 score: ")
    if test1 is None:
        print("Add student canceled.")
        return

    test2 = prompt_float("Test 2 score: ")
    if test2 is None:
        print("Add student canceled.")
        return

    test3 = prompt_float("Test 3 score: ")
    if test3 is None:
        print("Add student canceled.")
        return

    student = Student(name, student_id, test1, test2, test3)
    students.append(student)
    print(f"Student '{student.name}' added with average {student.average:.2f} and grade {student.grade}.")


def display_students(students):
    if not students:
        print("No student records available.")
        return

    header = f"{'Name':<20} {'ID':<12} {'Test1':>6} {'Test2':>6} {'Test3':>6} {'Average':>8} {'Grade':>6}"
    print("\nStudent Records")
    print("=" * len(header))
    print(header)
    print("-" * len(header))

    for student in students:
        print(f"{student.name:<20} {student.student_id:<12} {student.test1:>6.2f} {student.test2:>6.2f} {student.test3:>6.2f} {student.average:>8.2f} {student.grade:>6}")


def display_statistics(students):
    if not students:
        print("No records available to calculate statistics.")
        return

    averages = [student.average for student in students]
    highest = max(averages)
    lowest = min(averages)
    class_avg = round(sum(averages) / len(averages), 2)

    print("\nClass Statistics")
    print("=" * 30)
    print(f"Highest average: {highest:.2f}")
    print(f"Lowest average : {lowest:.2f}")
    print(f"Class average  : {class_avg:.2f}")


def search_student(students):
    if not students:
        print("No student records available to search.")
        return

    search_name = input("Enter student name to search (or type ESC to cancel): ").strip()
    if search_name.upper() == "ESC" or search_name == "\x1b":
        print("Search canceled.")
        return

    results = [student for student in students if search_name.lower() in student.name.lower()]
    if not results:
        print(f"No students found matching '{search_name}'.")
        return

    print(f"\nSearch results for '{search_name}':")
    display_students(results)


def print_menu():
    print("\nStudent Grade Calculator")
    print("=" * 25)
    print("1. Add new student record")
    print("2. Display all students")
    print("3. Display class statistics")
    print("4. Search student by name")
    print("5. Save records")
    print("ESC. Exit program")


def main():
    students = load_students(STORAGE_FILE)

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()
        if not choice:
            continue

        normalized = choice.upper()
        if normalized == "ESC" or choice == "\x1b":
            save_students(STORAGE_FILE, students)
            print("Exiting program. Goodbye!")
            break

        if normalized == "1":
            add_student(students)
            continue
        if normalized == "2":
            display_students(students)
            continue
        if normalized == "3":
            display_statistics(students)
            continue
        if normalized == "4":
            search_student(students)
            continue
        if normalized == "5":
            save_students(STORAGE_FILE, students)
            continue

        print("Invalid option. Please choose 1-5 or type ESC to exit.")


if __name__ == "__main__":
    main()
