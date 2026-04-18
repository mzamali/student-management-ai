import json
import os 

class FileHandler:
    def __init__(self,filename="students.json"):
        self.filename=filename
    def save_students(self,students):
        data=[]
        for student in students:
            data.append({
                "student_id": student.student_id,
                "name": student.name,
                "marks": student.marks
            })
        with open(self.filename, "w") as file:
           json.dump(data, file, indent=4)
    def load_students(self):
        if not os.path.exists(self.filename):
            return []
        with open(self.filename, "r") as file:
            try:
                data=json.load(file)
                return data
            except:
                return[]
   
