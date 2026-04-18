from models.student import Student
from ml.grade_predictor import GradePredictor

class StudentController:
    def __init__(self, service, view):
        self.service = service
        self.view = view
        self.predictor=GradePredictor()
        self.running = True
    

    def run(self):
        while self.running:
             self.view.display_menu()
             choice=self.view.get_choice()
             if choice == "1":
                self.add_student()
             elif choice == "2":
                self.view_all_students()
             elif choice == "3":
                self.search_student()
             elif choice == "4":
                self.update_student()
             elif choice == "5":
                self.delete_student()
             elif choice == "6":
                self.predict_grade()
             elif choice== "7":
                 self.exit_program()
             else:
                self.view.display_message("Invalid choice. Please enter 1-6.")

    def add_student(self):
       student_id, name, marks_input = self.view.get_student_details()
       try:
          marks = float(marks_input)
       except ValueError:
           self.view.display_message("Error: Marks must be a number")
           return
       student = Student(student_id, name, marks)
       result = self.service.add_student(student)
       self.view.display_message(result)

    def view_all_students(self):
        students = self.service.get_all_students()
        self.view.display_all_students(students)
    
    def search_student(self):
        student_id = self.view.get_id("Search")
        result = self.service.find_student_by_id(student_id)
        
        if isinstance(result, str):
            self.view.display_message(result)
        else:
            self.view.display_student(result)

    def update_student(self):
        student_id = self.view.get_id("Update")
        result = self.service.find_student_by_id(student_id)
        
        if isinstance(result, str):
            self.view.display_message(result)
            return
        
        existing_student = result
        new_name, new_marks_str = self.view.get_updated_details(existing_student)
        
        try:
            new_marks = float(new_marks_str)
        except ValueError:
            self.view.display_message("Error: Marks must be a number")
            return
        
        updated_student = Student(student_id, new_name, new_marks)
        update_result = self.service.update_student(student_id, updated_student)
        self.view.display_message(update_result)

    def delete_student(self):
        student_id = self.view.get_id("Delete")
        result = self.service.delete_student(student_id)
        self.view.display_message(result)

    def exit_program(self):
        self.view.display_message("Exiting program. Goodbye!")
        self.running = False
    def predict_grade(self):
        marks_input=self.view.get_marks_for_prediction()

        try:
            marks=float(marks_input)
        except ValueError:
            self.view.display_message("Error: Marks must be a number")
            return
        if marks < 0 or marks > 100:
            self.view.display_message("Error: Marks must be between 0 and 100")
            return
        grade=self.predictor.predict(marks)
        self.view.display_message(f"Marks: {marks} → Predicted Grade: {grade}")


      
    

