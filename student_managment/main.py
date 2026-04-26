import os
from file_handler import FileHandler
from classroom import Classroom
from student import Student


def display_menu():
    print("\n" + "=" * 30)
    print("     Student Management System")
    print("=" * 30)
    print("1. Add Student")
    print("2. Remove Student")
    print("3. Find Student")
    print("4. Print All Students")
    print("0. Exit")
    print("=" * 30)


def get_valid_name(prompt):
    """Prompt the user for a valid name."""
    while True:
        try:
            name = input(prompt).strip()
            if name.replace(" ", "").isalpha():
                return name
            print("❌ Invalid name. Names can only contain letters and spaces. Please try again.")
        except Exception as e:
            print(f"⚠️ An error occurred: {e}. Please try again.")


def get_valid_age(prompt):
    """Prompt the user for a valid age."""
    while True:
        try:
            age = input(prompt).strip()
            if age.isdigit():
                return int(age)
            print("❌ Invalid age. Please enter a numeric value.")
        except Exception as e:
            print(f"⚠️ An error occurred: {e}. Please try again.")


def get_file_path():
    """Prompt the user for a file name and return the absolute path."""
    while True:
        try:
            file_name = input("Enter the file name to use (default: students.txt): ").strip()
            return os.path.abspath(file_name if file_name else "students.txt")
        except Exception as e:
            print(f"⚠️ An error occurred: {e}. Please try again.")


def handle_add_student(classroom):
    name = get_valid_name("Enter student's name: ")
    age = get_valid_age("Enter student's age: ")
    grade = input("Enter student's grade: ").strip()

    if not grade:
        print("❌ Grade cannot be empty. Please try again.")
        return

    classroom.add_student(Student(name, age, grade))
    print(f"✅ Student {name} added successfully.")


def handle_remove_student(classroom):
    name = get_valid_name("Enter student's name to remove: ")
    if classroom.remove_student(name):
        print(f"✅ Student {name} removed successfully.")
    else:
        print(f"❌ Student {name} not found.")


def handle_find_student(classroom):
    name = get_valid_name("Enter student's name to find: ")
    student = classroom.find_student(name)
    print(student if student else f"❌ Student {name} not found.")


def handle_print_all(classroom):
    classroom.print_all()


def main():
    try:
        file_path = get_file_path()
        file_handler = FileHandler(file_path)
        classroom = Classroom(file_handler)

        print(f"\n✅ Using file: {file_path}")

        actions = {
            "1": lambda: handle_add_student(classroom),
            "2": lambda: handle_remove_student(classroom),
            "3": lambda: handle_find_student(classroom),
            "4": lambda: handle_print_all(classroom),
            "0": lambda: print("Exiting the program. Goodbye!") or exit(0),
        }

        while True:
            display_menu()
            try:
                choice = input("Enter your choice: ").strip()
                action = actions.get(choice, None)
                if action:
                    action()
                else:
                    print("❌ Invalid choice. Please select from the menu.")
            except KeyboardInterrupt:
                print("\n⚠️ Operation interrupted by the user. Returning to the main menu.")
            except Exception as e:
                print(f"⚠️ An unexpected error occurred: {e}. Please try again.")

    except KeyboardInterrupt:
        print("\n⚠️ Program interrupted by the user. Exiting...")
    except Exception as e:
        print(f"⚠️ An unexpected error occurred: {e}. Exiting...")


if __name__ == "__main__":
    main()
