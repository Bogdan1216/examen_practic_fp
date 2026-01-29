class Question:
    """
    A quiz question with:
      - id (int)
      - text (str)
      - options: list of strings
      - correct: string (must be one of options)
    """

    def __init__(self, qid, text, options, correct):
        """
        Create question.

        qid: int
        text: str
        options: list[str]
        correct: str
        """
        self._id = qid
        self._text = text
        self._options = options
        self._correct = correct

    def qid(self):
        """Return question id."""
        return self._id

    def text(self):
        """Return question text."""
        return self._text

    def options(self):
        """Return list of options."""
        return self._options

    def correct(self):
        """Return correct answer option."""
        return self._correct
