from QuizTwo.domain.validators import QuestionValidator, AnswerValidator
from QuizTwo.repository.question_repo import QuestionRepo
from QuizTwo.repository.quiz_repo import QuizRepo
from QuizTwo.services.quiz_service import QuizService


def test_one_answer_only():
    qrepo = QuestionRepo("questions.txt", QuestionValidator())
    quiz_repo = QuizRepo("quizzes_test.txt")
    service = QuizService(qrepo, quiz_repo, AnswerValidator())

    service.start()
    service.enter_quiz(1)

    # answer once
    qtext = service.quiz_current_text()
    # we don't know correct here, pick first option from file usually "a"/"3"/etc.
    # just use an option that exists in your questions.txt for that question
    ok, correct, answered = service.quiz_answer(service._session.current_question().options()[0])
    assert answered == 1

    # answer again should fail
    failed = False
    try:
        service.quiz_answer(service._session.current_question().options()[0])
    except ValueError:
        failed = True

    assert failed == True
