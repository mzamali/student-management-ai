class ConsoleView:
    def __init__(self):
        pass
    def display_menu(self):
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View All Students")
        print("3. Search Student by ID")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Predict Grade")
        print("7. Exit")
        print("=====================================")
    def get_choice(self):
        return input("Enter your choice (1-7): ")
    
    def get_student_details(self):
        print("\n----- Add New Student -----")
        student_id = input("Enter Student ID: ")
        name = input("Enter Student Name: ")
        marks_input = input("Enter Marks: ")
        return student_id,name,marks_input
    
    def get_id(self,action):
        print(f"\n----- {action} Student -----")
        student_id=input("Enter Student ID: ")
        return student_id


    def get_updated_details(self, existing_student):
        print(f"\n----- Update Student: {existing_student.student_id} -----")
        print(f"Current Name: {existing_student.name}")
        print(f"Current Marks: {existing_student.marks}")
        print("\nEnter new details (leave blank to keep current):")
        
        new_name = input("New Name: ")
        if new_name.strip() == "":
            new_name = existing_student.name
        
        new_marks = input("New Marks: ")
        if new_marks.strip() == "":
            new_marks = str(existing_student.marks)
        
        return new_name, new_marks
    
    def display_message(self,message):
        print(f"\n{message}")
    
    def display_student(self, student):
        print(f"\n----- Student Details -----")
        print(student)
    
    def display_all_students(self, students):
        if not students:
            print("\nNo student found")
        else:   
          print("\n----- All Students -----") 
          for student in students:
            print(student)
    def get_marks_for_prediction(self):
        print("\n----- Predict Grade -----")
        marks_input=input("Enter marks (0-100): ")
        return marks_input
