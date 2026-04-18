
class StudentService:
    def __init__(self,repository):
        self.repository=repository
    def add_student(self,student):
        if not student.student_id or student.student_id.strip()== "" :
            return "Error: Student ID cannot be empty"
        if not student.name or student.name.strip() == "":
            return "Error: Name cannot be empty"
        if student.marks < 0 or student.marks > 100:
            return "Error: Marks must be between 0 and 100"
        if self.repository.find_by_id(student.student_id):
            return "Error: Student ID already exists"
        self.repository.add(student)
        return "Student added successfully"
    def get_all_students(self):
        return self.repository.get_all()
    def find_student_by_id(self, student_id):
        if not student_id or student_id.strip() == "":
            return "Error: Student ID cannot be empty"
        
        student = self.repository.find_by_id(student_id)
        if not student:
            return "Error: Student not found"
        
        return student    
    def update_student(self,student_id,updated_student):
        if not student_id or student_id.strip() == "":
            return "Error: Student ID cannot be empty!"
        existing=self.repository.find_by_id(student_id)
        if not existing:
            return "Error: Student not found"
        if not updated_student.name or updated_student.name.strip() == "":
            return "Error: Student name cannot be empty"
        if updated_student.marks < 0 or updated_student.marks > 100 :
            return "Error: Marks must be between 0 and 100"
        success=self.repository.update(student_id,updated_student)
        if success:
            return "Student updated successfully"
        else:
            return "Error: Update failed"
    def delete_student(self, student_id):
        if not student_id or student_id.strip() == "":
            return "Error: Student ID cannot be empty"
        
        existing = self.repository.find_by_id(student_id)
        if not existing:
            return "Error: Student not found"
        
        success = self.repository.delete(student_id)
        if success:
            return "Student deleted successfully"
        else:
            return "Error: Delete failed"