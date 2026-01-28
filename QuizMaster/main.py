from QuizMaster.repository.question_repo import QuestionRepository
from QuizMaster.controller.controller import Controller
from QuizMaster.ui.console import Ui

def main():
    repo=QuestionRepository("master_questions.txt")
    controller=Controller(repo)
    ui=Ui(controller)
    ui.run()


if __name__== "__main__":
    main()