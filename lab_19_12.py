import os 

class Student:
    def __init__(self, name, age, grade):
        self.name = name
        self.age = age
        self.grade = grade
    
    def __str__(self):
        return f"{self.name} is a {self.age} year old student in grade {self.grade}."
    
    def to_file(self):
        return f"{self.name},Age={self.age},Grade={self.grade}"
    
class Classroom:
 
    def __init__(self):
       
        self.students = []
    def add_student(self, student):
    
        self.students.append(student)
        self.write_all()
    def remove_student(self, name):
       
        for student in self.students:
            if student.name == name:
                self.students.remove(student)
                return True
        return False
    def find_student(self, name):
        
        for student in self.students:
            if student.name == name:
                return student
        return None
    
    def write_all(self):
        """write all students in a file"""
        try:
            if(os.path.exists("students.txt")):
                with open("students.txt", "w") as file:
                    for student in self.students:
                        file.write(student.to_file() + "\n")
            #  with open("students.txt", "a") as file:
            #         file.write(student.to_file_format)
            #         for student in self.students:
            #             file.write(student.to_file() + "\n")
        except Exception as e:
            print(f"Error writing to file: {e}")

    def read_all(self):
        """read all students from a file"""
        try:
            if not os.path.exists("students.txt"):
                temp_list = []
                with open("students.txt", "r") as file:
                    for line in file:
                        name, age, grades = line.strip().split(",")
                        name = name.strip()
                        age = age.strip()
                        grades = list(map(int, grades.split()))
                        student = Student(name, age, grades)
                        temp_list.append(student)
                return temp_list
            else:
                print("File not found.")
                return
        except Exception as e:
            print(f"Error reading from file: {e}")

    def print_all(self):
        self.read_all()
        for student in self.students:
            print(student)




    
def main():
    
    classroom = Classroom()
    
    while True:
        try:
            print("\nStudent Management System")
            print("1. Add Student")
            print("2. Remove Student")
            print("3. Find Student")
            print("4. Exit")
            print("5. Print All")
            choice = input("Enter your choice: ")

            if choice == '1':
                name = input("Enter student's name: ")
                age = int(input("Enter student's age: "))
                grades = list(map(int, input("Enter student's grades separated by space: ").split()))
                student = Student(name, age, grades)
                classroom.add_student(student)
                print(f"Student {name} added successfully.")
            elif choice == '2':
                name = input("Enter student's name to remove: ")
                if classroom.remove_student(name):
                    print(f"Student {name} removed successfully.")
                else:
                    print(f"Student {name} not found.")
            elif choice == '3':
                name = input("Enter student's name to find: ")
                student = classroom.find_student(name)
                if student:
                    print(student)
                else:
                    print(f"Student {name} not found.")
            elif choice == '4':
                        print("Exiting the program.")
                        break
            elif choice =='5':
                    classroom.print_all()
            elif choice =='6':
                    classroom.print_all()
            else:
                raise Exception("Unknown choice")
        except ValueError as e :
            print(e)
        except KeyboardInterrupt as e :
            print("Program interrupted.")
            break
        except Exception as e:
            print(f"An error occurred: {e}")
    
if __name__ == "__main__":
    main()