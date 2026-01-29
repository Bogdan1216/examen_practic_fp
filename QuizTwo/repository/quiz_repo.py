class QuizRepo:
    """
    Stores completed quizzes in quizzes.txt.
    """

    def __init__(self, filename):
        """
        filename: str
        """
        self._filename = filename

    def append_quiz(self, quiz_questions, answers):
        """
        Append a quiz to file.

        quiz_questions: list[Question]
        answers: dict[qid -> user_answer]
        """
        # ensure file exists / can be opened
        f = open(self._filename, "a")

        f.write("QUIZ\n")
        i = 0
        while i < len(quiz_questions):
            q = quiz_questions[i]
            qid = q.qid()
            user_ans = ""
            if qid in answers:
                user_ans = answers[qid]

            line = str(qid) + "|" + q.text() + "|" + q.correct() + "|" + user_ans + "\n"
            f.write(line)
            i += 1
        f.write("END\n")
        f.close()

    def load_all_items(self):
        """
        Load review items from quizzes.txt.
        Returns list of dicts: {qid, text, correct, user}
        If file missing -> returns empty list (no crash).
        If corrupted -> raises ValueError.
        """
        try:
            f = open(self._filename, "r")
        except OSError:
            return []

        lines = f.read().splitlines()
        f.close()

        items = []
        i = 0
        in_quiz = False
        while i < len(lines):
            line = lines[i].strip()
            i += 1

            if line == "QUIZ":
                in_quiz = True
                continue

            if line == "END":
                in_quiz = False
                continue

            if in_quiz:
                parts = line.split("|")
                if len(parts) != 4:
                    raise ValueError("Corrupted quizzes.txt")
                try:
                    qid = int(parts[0])
                except ValueError:
                    raise ValueError("Corrupted quizzes.txt (bad id)")

                item = {
                    "qid": qid,
                    "text": parts[1],
                    "correct": parts[2],
                    "user": parts[3]
                }
                items.append(item)

        return items
