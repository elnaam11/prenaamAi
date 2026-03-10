class Student:
    def __init__(self, student_id, name, age):
        self.student_id = student_id
        self.name = name
        self.age = age

class StudentRegistrationSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, age):
        if student_id in self.students:
            print("Student with this ID already exists.")
        else:
            self.students[student_id] = Student(student_id, name, age)
            print(f"Student {name} added successfully!")

    def remove_student(self, student_id):
        if student_id in self.students:
            del self.students[student_id]
            print(f"Student with ID {student_id} removed successfully.")
        else:
            print("No student found with this ID.")

    def list_students(self):
        if not self.students:
            print("No students registered.")
        else:
            for student_id, student in self.students.items():
                print(f"ID: {student.student_id}, Name: {student.name}, Age: {student.age}")

    def update_student(self, student_id, name=None, age=None):
        if student_id in self.students:
            student = self.students[student_id]
            if name:
                student.name = name
            if age:
                student.age = age
            print(f"Student with ID {student_id} updated successfully.")
        else:
            print("No student found with this ID.")

    def exit_system(self):
        print("Exiting the system.")
        exit()

if __name__ == '__main__':
    system = StudentRegistrationSystem()
    while True:
        print("1. Add Student\n2. Remove Student\n3. List Students\n4. Update Student\n5. Exit")
        choice = input("Enter your choice: ")
        if choice == '1':
            student_id = input("Enter Student ID: ")
            name = input("Enter Student Name: ")
            age = int(input("Enter Student Age: "))
            system.add_student(student_id, name, age)
        elif choice == '2':
            student_id = input("Enter Student ID to remove: ")
            system.remove_student(student_id)
        elif choice == '3':
            system.list_students()
        elif choice == '4':
            student_id = input("Enter Student ID to update: ")
            name = input("Enter new name (or press enter to skip): ")
            age_input = input("Enter new age (or press enter to skip): ")
            age = int(age_input) if age_input else None
            system.update_student(student_id, name if name else None, age)
        elif choice == '5':
            system.exit_system()
        else:
            print("Invalid choice. Please try again.")
