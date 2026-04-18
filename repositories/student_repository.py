from models.student import Student
from utils.file_handler import FileHandler
from ml.train_model import Trainer

class StudentRepository:
    def __init__(self):
        self.students=[]
        self.train_model= Trainer()
        self.file_handler = FileHandler()
        self.load_from_file()
    def add(self,student):
        self.students.append(student)
        self.save_to_file()
        print("Calling train_model()...")
        self.train_model.train_model()
        print("train_model() completed")
    def get_all(self):
        return self.students
    def find_by_id(self,student_id):
        for student in self.students:
            if student.student_id==student_id:
                return student
        return None
    def update(self,student_id,updated_student):
        for i in range(len(self.students)):
            if self.students[i].student_id==student_id:
                self.students[i]=updated_student
                self.save_to_file()
                return True
        return False
    def delete(self,student_id):
        for student in self.students:
            if student.student_id==student_id:
                self.students.remove(student)
                self.save_to_file()
                return True
        return False
    def load_from_file(self):
        data=self.file_handler.load_students()

        for item in data:
            student =Student(item["student_id"],item["name"],item["marks"])
            self.students.append(student)

    def save_to_file(self):
        self.file_handler.save_students(self.students)
