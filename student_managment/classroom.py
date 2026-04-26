from student import Student


class Classroom:
    def __init__(self, file_handler):
        self.file_handler = file_handler
        self.students = self.load_students()

    def load_students(self):
        """Load students from the file."""
        lines = self.file_handler.read_all()
        return [Student.from_file(line) for line in lines if line.strip()]

    def save_students(self):
        """Save all students to the file."""
        data = [student.to_file() + "\n" for student in self.students]
        self.file_handler.write_all(data)

    def add_student(self, student):
        self.students.append(student)
        self.save_students()

    def remove_student(self, name):
        for student in self.students:
            if student.name == name:
                self.students.remove(student)
                self.save_students()
                return True
        return False

    def find_student(self, name):
        for student in self.students:
            if student.name == name:
                return student
        return None

    def print_all(self):
        if not self.students:
            print("No students found.")
        else:
            for student in self.students:
                print(student)
