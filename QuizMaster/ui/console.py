class Ui:
    def __init__(self,controller):
        self._controller=controller

    @staticmethod
    def print_menu():
        print("\nQuizMaster 2000")
        print("Commands:")
        print("add <id>;<text>;<choice_a>;<choice_b>;<choice_c>;<correct_choice>;<difficulty>")
        print("create <difficulty> <number_of_questions> <file>")
        print("start <file>")
        print("exit")

    def _add_ui(self,cmd : str):
        self._controller.add_from_cmd(cmd)
        print("Question added to master list")

    def _create_ui(self, cmd : str):
        parts=cmd.split()
        if len(parts)!=4 :
            print("Invalid create! Use : create <difficulty>;<number_of_questions>;<file>")
            return
        diff=parts[1]
        try:
            n=int(parts[2])
        except ValueError:
            print("Number of questions must be an integer!")
            return
        out_file=parts[3]
        self._controller.create_quiz(diff,n,out_file)
        print(f"Quiz created and saved in {out_file}")

    def start_ui(self,cmd : str):
        parts=cmd.split()
        if len(parts) != 2:
            print("Invalid start!Use : start <file>")

        file_name=parts[1]

        try:
            questions=self._controller.load_from_file(file_name)
        except Exception:
            print("Could not open Quiz file!")
            return

        score=0
        max_score=0

        print("QUIZ START:")
        for q in questions:
            print("\n"+q.text)

            for label,choice_text in q.choices():
                print(f"{label} ) {choice_text})")
            points=self._controller.compute_points(q.difficulty)
            max_score+=points

            ans=input("Answer(a/b/c): ").strip().lower()
            while ans not in ["a","b","c"]:
                ans = input("Answer(a/b/c): ").strip().lower()
            if ans==q.correct:
                score+=points
            print("FINISH!")
            print(f"Score : {score}/{max_score}")


    def run(self):
        self.print_menu()
        while True:
            cmd=input("\n>>>").strip()
            if cmd=="":
                continue
            if cmd=="exit":
                print("Bye!")
                return
            try:
                if cmd.startswith("add"):
                    self._add_ui(cmd)
                elif cmd.startswith("create"):
                    self._create_ui(cmd)
                elif cmd.startswith("start"):
                    self.start_ui(cmd)
                else:
                    print("Unknown command!")
            except Exception as ex:
                print("Error:",ex)




