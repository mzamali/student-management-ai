
from repositories.student_repository import StudentRepository
from services.student_service import StudentService
from views.console_view import ConsoleView
from controllers.student_controller import StudentController

def main():
    repo= StudentRepository()

    service = StudentService(repo)

    view = ConsoleView()

    controller = StudentController(service, view)

    controller.run()

if __name__== "__main__":
    main()