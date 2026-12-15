from student import Student
from student_manager import StudentManager
from storage import load_students, save_students
from student_api import get_user_details

DATA_FILE = "students.json"


def read_int(prompt):
    """Read a valid positive integer from user input."""
    while True:
        try:
            value = int(input(prompt))
            if value <= 0:
                print("Please enter a positive number.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a whole number.")


def read_marks(prompt):
    """Read valid marks between 0 and 100 from user input."""
    while True:
        try:
            marks = float(input(prompt))
            if 0 <= marks <= 100:
                return marks
            print("Marks must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def show_class_statistics(manager):
    """Display summary statistics for all enrolled students."""
    if not manager.students:
        print("No students available to calculate statistics.")
        return

    percentages = [s.calculate_percentage() for s in manager.students]
    average = sum(percentages) / len(percentages)
    topper = max(manager.students, key=lambda s: s.calculate_percentage())

    print("\n--- Class Statistics ---")
    print(f"Total Students : {len(manager.students)}")
    print(f"Class Average  : {average:.2f}%")
    print(f"Top Performer  : {topper.name} ({topper.calculate_percentage():.2f}%)")


def main():
    manager = StudentManager()
    manager.students = load_students(DATA_FILE, Student)

    while True:
        print("\n===== Student Management System =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Find Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Class Statistics")
        print("7. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            name = input("Enter student name: ").strip()
            age = read_int("Enter student age: ")
            python = read_marks("Enter Python marks (0-100): ")
            mathematics = read_marks("Enter Mathematics marks (0-100): ")
            communication = read_marks("Enter Communication marks (0-100): ")

            student = Student(name, age, python, mathematics, communication)
            manager.add_student(student)
            save_students(manager.students, DATA_FILE)
            print("Student added successfully.")

        elif choice == "2":
            manager.view_students()

        elif choice == "3":
            name = input("Enter student name: ").strip()
            student = manager.find_student(name)

            if student:
                student.display()
                student.grade()

                user_id = manager.students.index(student) + 1
                api_data = get_user_details(user_id)
                if api_data:
                    print("\n--- External API Profile ---")
                    print("Email  :", api_data.get("email", "N/A"))
                    print("Phone  :", api_data.get("phone", "N/A"))
                    print("City   :", api_data.get("address", {}).get("city", "N/A"))
            else:
                print("Student not found.")

        elif choice == "4":
            name = input("Enter student name: ").strip()
            python = read_marks("Enter new Python marks (0-100): ")
            mathematics = read_marks("Enter new Mathematics marks (0-100): ")
            communication = read_marks("Enter new Communication marks (0-100): ")

            if manager.update_student(name, python, mathematics, communication):
                save_students(manager.students, DATA_FILE)
                print("Student updated successfully.")
            else:
                print("Student not found.")

        elif choice == "5":
            name = input("Enter student name: ").strip()

            if manager.delete_student(name):
                save_students(manager.students, DATA_FILE)
                print("Student deleted successfully.")
            else:
                print("Student not found.")

        elif choice == "6":
            show_class_statistics(manager)

        elif choice == "7":
            print("Exiting application.")
            break

        else:
            print("Invalid choice. Please select 1-7.")


if __name__ == "__main__":
    main()
