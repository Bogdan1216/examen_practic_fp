import random
from QuizTwo.domain.quiz_session import QuizSession


class QuizService:

    def __init__(self, question_repo, quiz_repo, answer_validator):
        """
        question_repo: QuestionRepo
        quiz_repo: QuizRepo
        answer_validator: AnswerValidator
        """
        self._qrepo = question_repo
        self._quiz_repo = quiz_repo
        self._ans_validator = answer_validator

        self._state = "idle"
        self._session = None
        self._review_items = []
        self._review_index = 0

    def start(self):
        """
        Load questions and enter idle state.
        """
        self._qrepo.load()
        self._state = "idle"
        self._session = None

    def state(self):
        """Return current state: idle/quiz/review."""
        return self._state

    #  idle commands

    def enter_quiz(self, n):
        """
        Enter quiz state and select n random questions.
        Immediately sets current question to first.
        """
        all_q = self._qrepo.get_all()
        if n <= 0:
            raise ValueError("n must be > 0")
        if n > len(all_q):
            raise ValueError("Not enough questions in questions.txt")

        selected = self._random_select(all_q, n)
        self._session = QuizSession(selected)
        self._state = "quiz"

    def enter_review(self):
        """
        Enter review state, load items from quizzes.txt.
        Immediately set index to first item.
        """
        self._review_items = self._quiz_repo.load_all_items()
        self._review_index = 0
        self._state = "review"

    # quiz state operations

    def quiz_current_text(self):
        """
        Return current question text (only text).
        """
        return self._session.current_question().text()

    def quiz_next(self):
        """
        Move to next question (if possible).
        """
        idx = self._session.index()
        if idx < len(self._session.questions()) - 1:
            self._session.set_index(idx + 1)

    def quiz_prev(self):
        """
        Move to previous question (if possible).
        """
        idx = self._session.index()
        if idx > 0:
            self._session.set_index(idx - 1)

    def quiz_answer(self, answer):
        """
        Answer current question with 'answer' (string).
        Only one answer allowed per question.
        Returns tuple (is_correct, correct_count, answered_count).
        """
        q = self._session.current_question()
        qid = q.qid()

        if self._session.has_answer(qid):
            raise ValueError("You already answered this question")

        self._ans_validator.validate(q, answer)

        is_correct = (answer == q.correct())
        self._session.set_answer(qid, answer, is_correct)

        return (is_correct, self._session.correct_count(), self._session.answered_count())

    def quiz_finished(self):
        """
        Return True if all questions answered.
        """
        return self._session.is_finished()

    def exit_quiz(self):
        """
        Exit quiz state:
          - save quiz questions + answers to quizzes.txt
          - go to idle
        """
        if self._session is not None:
            self._quiz_repo.append_quiz(self._session.questions(), self._session.answers())
        self._session = None
        self._state = "idle"

    #  review state operations

    def review_has_items(self):
        """Return True if there are items to review."""
        return len(self._review_items) > 0

    def review_current(self):
        """
        Return current review item dict with keys:
          qid, text, correct, user
        """
        if len(self._review_items) == 0:
            return None
        return self._review_items[self._review_index]

    def review_next(self):
        """Move to next review item if possible."""
        if self._review_index < len(self._review_items) - 1:
            self._review_index += 1

    def review_prev(self):
        """Move to previous review item if possible."""
        if self._review_index > 0:
            self._review_index -= 1

    def exit_review(self):
        """Exit review state and return to idle."""
        self._state = "idle"



    def _random_select(self, questions, n):
        """
        Select n random distinct questions from list.
        """
        pool = []
        i = 0
        while i < len(questions):
            pool.append(questions[i])
            i += 1

        selected = []
        while len(selected) < n:
            idx = random.randint(0, len(pool) - 1)
            selected.append(pool[idx])
            pool.pop(idx)

        return selected
