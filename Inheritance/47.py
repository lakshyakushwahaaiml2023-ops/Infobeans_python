'''47. School ERP System

Features:

attendance
exams
student records
teacher management
'''


class Student:
    def __init__(self, roll_number, name, student_class):
        self.roll_number = roll_number
        self.name = name
        self.student_class = student_class
        self.attendance = {}
        self.exam_results = {}

    def mark_attendance(self, date, present):
        self.attendance[date] = "Present" if present else "Absent"

    def add_exam_result(self, subject, marks):
        self.exam_results[subject] = marks

    def display(self):
        print(f"{self.roll_number} | {self.name} | Class: {self.student_class}")
        if self.attendance:
            print("Attendance:", ", ".join(f"{date}: {status}" for date, status in self.attendance.items()))
        if self.exam_results:
            print("Exams:", ", ".join(f"{subject}: {marks}" for subject, marks in self.exam_results.items()))


class Teacher:
    def __init__(self, employee_id, name, subject):
        self.employee_id = employee_id
        self.name = name
        self.subject = subject

    def display(self):
        print(f"{self.employee_id} | {self.name} | Subject: {self.subject}")


class SchoolERP:
    def __init__(self):
        self.__students = {}
        self.__teachers = {}

    def add_student(self, student):
        self.__students[student.roll_number] = student

    def add_teacher(self, teacher):
        self.__teachers[teacher.employee_id] = teacher

    def mark_attendance(self, roll_number, date, present):
        student = self.__students.get(roll_number)
        if student is None:
            print("Student not found.")
            return
        student.mark_attendance(date, present)
        print(f"Attendance marked for {student.name}.")

    def add_exam_result(self, roll_number, subject, marks):
        student = self.__students.get(roll_number)
        if student is None:
            print("Student not found.")
            return
        student.add_exam_result(subject, marks)
        print(f"Exam result added for {student.name}.")

    def display_student_records(self):
        for student in self.__students.values():
            student.display()
            print()

    def display_teachers(self):
        print("Teachers:")
        for teacher in self.__teachers.values():
            teacher.display()


erp = SchoolERP()
student = Student("1001", "Lakshya", "12-A")
erp.add_student(student)
erp.add_teacher(Teacher("T001", "Mrs. Sharma", "Mathematics"))
erp.mark_attendance("1001", "2026-11-29", True)
erp.add_exam_result("1001", "Mathematics", 92)
print()
erp.display_student_records()
erp.display_teachers()
