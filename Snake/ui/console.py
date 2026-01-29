class Console:

    def __init__(self, service):
        self._service = service

    def run(self):
        print("Snake Game")
        print("Commands:")
        print(" up | down | left | right")
        print(" move <n>")
        print(" exit")

        while not self._service.is_game_over():
            self._draw()
            cmd = input(">").strip()

            if cmd == "":
                continue

            if cmd == "exit":
                print("Game ended.")
                return

            if cmd in ["up", "down", "left", "right"]:
                try:
                    self._service.change_direction(cmd)
                except ValueError as e:
                    print("Error:", e)
                continue

            parts = cmd.split()
            if parts[0] == "move":
                try:
                    n = int(parts[1])
                    self._service.move(n)
                except:
                    print("Error: invalid move command")
            else:
                print("Unknown command")

        print("Game over!")
        self._draw()

    def _draw(self):
        size = self._service.get_board().get_size()
        apples = self._service.get_board().get_apples()
        snake = self._service.get_snake().get_body()

        for i in range(size):
            for j in range(size):
                if (i, j) == snake[0]:
                    print("*", end=" ")
                elif (i, j) in snake:
                    print("+", end=" ")
                elif (i, j) in apples:
                    print("a", end=" ")
                else:
                    print(".", end=" ")
            print()
        print()
