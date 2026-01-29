class Console:
    """
    Console UI. Handles user input and catches all errors.
    """

    def __init__(self, service):
        self._service = service

    def run(self):
        try:
            self._service.start()
        except ValueError as e:
            print("Error:", e)
            print("Program cannot start.")
            return

        print("Quiz Program")
        print("Commands (idle): quiz <n>, review, exit")
        print("Commands (quiz): next, prev, answer <option>, exit")
        print("Commands (review): next, prev, exit")
        print()

        while True:
            try:
                st = self._service.state()

                if st == "idle":
                    if self._run_idle() == "exit":
                        return
                elif st == "quiz":
                    if self._run_quiz() == "exit":
                        return
                elif st == "review":
                    if self._run_review() == "exit":
                        return
                else:
                    print("Error: invalid state")
                    return

            except Exception as e:
                # UI must not crash
                print("Error:", e)

    def _run_idle(self):
        """
        Idle state commands:
          - quiz <n>
          - review
          - exit
        """
        cmd = input("idle>").strip()
        if cmd == "":
            print("Error: empty command")
            return

        if cmd == "exit":
            return "exit"

        if cmd == "review":
            try:
                self._service.enter_review()
            except ValueError as e:
                print("Error:", e)
            return

        parts = cmd.split()
        if len(parts) == 2 and parts[0] == "quiz":
            # type validation in UI
            try:
                n = int(parts[1])
            except ValueError:
                print("Error: n must be integer")
                return
            try:
                self._service.enter_quiz(n)
                print(self._service.quiz_current_text())
            except ValueError as e:
                print("Error:", e)
            return

        print("Error: invalid command (idle)")
        return

    def _run_quiz(self):
        """
        Quiz state commands:
          - next / prev
          - answer <option>
          - exit
        Auto-exit to idle when all questions answered.
        """
        cmd = input("quiz>").strip()
        if cmd == "":
            print("Error: empty command")
            return

        if cmd == "exit":
            self._service.exit_quiz()
            return

        if cmd == "next":
            self._service.quiz_next()
            print(self._service.quiz_current_text())
            return

        if cmd == "prev":
            self._service.quiz_prev()
            print(self._service.quiz_current_text())
            return

        parts = cmd.split()
        if len(parts) >= 2 and parts[0] == "answer":
            # option can have spaces -> join rest
            option = ""
            i = 1
            while i < len(parts):
                if option != "":
                    option += " "
                option += parts[i]
                i += 1

            try:
                ok, correct, answered = self._service.quiz_answer(option)
                if ok:
                    print("Correct!")
                else:
                    print("Wrong!")
                print("Correct answers:", correct, " / Answers given:", answered)
            except ValueError as e:
                print("Error:", e)

            if self._service.quiz_finished():
                # auto exit to idle + save
                self._service.exit_quiz()
                print("Quiz finished. Returning to idle.")
            else:
                print(self._service.quiz_current_text())
            return

        print("Error: invalid command (quiz)")
        return

    def _run_review(self):
        """
        Review state:
          - shows first item immediately
          - next/prev navigation
          - exit -> idle
        """
        if not self._service.review_has_items():
            print("No quizzes to review.")
            self._service.exit_review()
            return

        item = self._service.review_current()
        self._print_review_item(item)

        cmd = input("review>").strip()
        if cmd == "":
            print("Error: empty command")
            return

        if cmd == "exit":
            self._service.exit_review()
            return

        if cmd == "next":
            self._service.review_next()
            return

        if cmd == "prev":
            self._service.review_prev()
            return

        print("Error: invalid command (review)")
        return

    def _print_review_item(self, item):
        """
        Print a review item: question, user answer, correct answer.
        """
        print("Question:", item["text"])
        print("Your answer:", item["user"])
        print("Correct answer:", item["correct"])
        print()
