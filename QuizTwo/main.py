from QuizTwo.domain.validators import QuestionValidator, AnswerValidator
from QuizTwo.repository.question_repo import QuestionRepo
from QuizTwo.repository.quiz_repo import QuizRepo
from QuizTwo.services.quiz_service import QuizService
from QuizTwo.ui.console import Console

def main():
    q_validator = QuestionValidator()
    a_validator = AnswerValidator()

    qrepo = QuestionRepo("questions.txt", q_validator)
    quiz_repo = QuizRepo("quizzes.txt")

    service = QuizService(qrepo, quiz_repo, a_validator)
    ui = Console(service)
    ui.run()

main()
