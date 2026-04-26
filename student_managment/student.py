class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade

    def __str__(self):
        return f"{self.name} is a {self.age}-year-old student in grade {self.grade}."

    def to_file(self):
        return f"{self.name},{self.age},{self.grade}"

    @staticmethod
    def from_file(line):
        name, age, grade = line.strip().split(",")
        return Student(name, int(age), grade)
