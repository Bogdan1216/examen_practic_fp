class QuestionValidator:
    """
    Validates Question objects.
    """

    def validate(self, q):
        """
        Raises ValueError if question is invalid.
        """
        if q.qid() is None:
            raise ValueError("Question id missing")
        if q.text() is None or q.text().strip() == "":
            raise ValueError("Question text missing")

        opts = q.options()
        if opts is None or len(opts) == 0:
            raise ValueError("Question options missing")

        # correct must be one of options
        ok = False
        i = 0
        while i < len(opts):
            if opts[i] == q.correct():
                ok = True
            i += 1
        if not ok:
            raise ValueError("Correct answer is not in options")


class AnswerValidator:
    """
    Validates an answer for a given question.
    """

    def validate(self, question, answer):
        """
        Raises ValueError if answer is not one of the options.
        """
        opts = question.options()
        i = 0
        ok = False
        while i < len(opts):
            if opts[i] == answer:
                ok = True
            i += 1
        if not ok:
            raise ValueError("Answer must be one of the question options")
