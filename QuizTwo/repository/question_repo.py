from QuizTwo.domain.question import Question


class QuestionRepo:
    """
    Reads questions from questions.txt at program start.
    """

    def __init__(self, filename, validator):
        """
        filename: str
        validator: QuestionValidator
        """
        self._filename = filename
        self._validator = validator
        self._questions = []

    def load(self):
        """
        Load questions from file.
        If file missing/corrupted -> raises ValueError with clear message.
        """
        self._questions = []

        try:
            f = open(self._filename, "r")
        except OSError:
            raise ValueError("questions.txt missing")

        lines = f.read().splitlines()
        f.close()

        i = 0
        while i < len(lines):
            line = lines[i].strip()
            i += 1
            if line == "":
                continue

            parts = line.split("|")
            if len(parts) < 6:
                raise ValueError("Corrupted questions.txt line: " + line)

            try:
                qid = int(parts[0])
            except ValueError:
                raise ValueError("Invalid question id in line: " + line)

            text = parts[1]
            o1 = parts[2]
            o2 = parts[3]
            o3 = parts[4]
            correct = parts[5]

            q = Question(qid, text, [o1, o2, o3], correct)
            self._validator.validate(q)
            self._questions.append(q)

        if len(self._questions) == 0:
            raise ValueError("No questions loaded")

    def get_all(self):
        """
        Return all loaded questions.
        """
        return self._questions
