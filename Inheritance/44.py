'''44. Online Examination System

Features:

Student
Exam
Result

Use abstract classes for exams.'''

from abc import ABC, abstractmethod


class Exam(ABC):
    @abstractmethod
    def calculate_marks(self):
        pass

    @abstractmethod
    def display_details(self):
        pass


class WrittenExam(Exam):
    def __init__(self, subject, theory_marks, practical_marks):
        self.subject = subject
        self.theory_marks = theory_marks
        self.practical_marks = practical_marks

    def calculate_marks(self):
        return self.theory_marks + self.practical_marks

    def display_details(self):
        print(f"Written Exam | Subject: {self.subject} | Total: {self.calculate_marks()}")


class MultipleChoiceExam(Exam):
    def __init__(self, subject, correct_answers, total_questions):
        self.subject = subject
        self.correct_answers = correct_answers
        self.total_questions = total_questions

    def calculate_marks(self):
        if self.total_questions == 0:
            return 0
        return round((self.correct_answers / self.total_questions) * 100, 2)

    def display_details(self):
        print(f"MCQ Exam | Subject: {self.subject} | Score: {self.calculate_marks()}%")


class Student:
    def __init__(self, roll_number, name):
        self.roll_number = roll_number
        self.name = name


class Result:
    def __init__(self, student, exam):
        self.student = student
        self.exam = exam

    def display(self):
        print(f"Result for {self.student.name} (Roll: {self.student.roll_number})")
        self.exam.display_details()


student = Student("1001", "Lakshya")
Result(student, WrittenExam("Python", 75, 20)).display()
print()
Result(student, MultipleChoiceExam("Computer Science", 18, 20)).display()
