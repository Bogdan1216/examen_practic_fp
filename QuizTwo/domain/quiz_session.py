class QuizSession:
    """
    Holds a running quiz:
      - selected questions
      - current index
      - user answers (qid -> answer)
      - stats (correct count)
    """

    def __init__(self, questions):
        """
        questions: list[Question]
        """
        self._questions = questions
        self._index = 0
        self._answers = {}  # qid -> answer
        self._correct_count = 0

    def questions(self):
        """Return list of quiz questions."""
        return self._questions

    def index(self):
        """Return current question index."""
        return self._index

    def set_index(self, idx):
        """Set current question index."""
        self._index = idx

    def current_question(self):
        """Return current Question."""
        return self._questions[self._index]

    def has_answer(self, qid):
        """Return True if question id already answered."""
        return qid in self._answers

    def set_answer(self, qid, answer, is_correct):
        """
        Store answer for qid.
        If is_correct is True, increases correct count.
        """
        self._answers[qid] = answer
        if is_correct:
            self._correct_count += 1

    def answers(self):
        """Return answers dict."""
        return self._answers

    def correct_count(self):
        """Return number of correct answers so far."""
        return self._correct_count

    def answered_count(self):
        """Return number of answers given so far."""
        return len(self._answers)

    def is_finished(self):
        """Return True if all questions were answered."""
        return len(self._answers) == len(self._questions)
