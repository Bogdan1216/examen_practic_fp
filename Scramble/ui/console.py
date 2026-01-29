class Console:

    def __init__(self, service):
        self._service = service

    def run(self):
        game = self._service.start_game()
        print(game.get_current(), "[score is:", game.get_score(), "]")

        while True:
            if game.get_score() == 0:
                print("You lost!")
                return

            if game.is_won():
                print("You won! Your score is", game.get_score())
                return

            command = input(">").strip()

            if command == "":
                print("Error: empty command")
                continue

            if command == "exit":
                print("Game ended.")
                return

            if command == "undo":
                self._service.undo(game)
                print(game.get_current(), "[score is:", game.get_score(), "]")
                continue

            parts = command.split()


            if parts[0] != "swap":
                print("Error: unknown command")
                continue


            if len(parts) != 6:
                print("Error: invalid swap format. Use: swap <w1> <l1> - <w2> <l2>")
                continue

            if parts[3] != "-":
                print("Error: missing '-' in swap command")
                continue


            try:
                w1 = int(parts[1])
                l1 = int(parts[2])
                w2 = int(parts[4])
                l2 = int(parts[5])
            except ValueError:
                print("Error: word and letter indices must be integers")
                continue

            try:
                self._service.swap_letters(game, w1, l1, w2, l2)
            except ValueError as e:
                print("Error:", e)
                continue

            print(game.get_current(), "[score is:", game.get_score(), "]")
