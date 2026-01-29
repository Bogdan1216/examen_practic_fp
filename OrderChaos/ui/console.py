from texttable import Texttable

class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        print("Order and Chaos (NO AI)")
        print("Commands:")
        print(" move <row> <col> <symbol>")
        print(" exit")
        print("")

        while True:
            self._draw()

            if self._service.is_game_over():
                print("Winner:", self._service.get_winner())
                return

            print("Turn:", self._service.get_turn())
            cmd = input(">").strip()

            if cmd == "exit":
                return

            parts = cmd.split()
            if len(parts) != 4 or parts[0] != "move":
                print("Invalid command")
                continue

            try:
                r = int(parts[1])
                c = int(parts[2])
                s = parts[3]
                self._service.make_move(r, c, s)
            except ValueError as e:
                print("Error:", e)

    def _draw(self):
        b = self._service.get_board().all()
        t = Texttable()
        t.header([" ", "0", "1", "2", "3", "4", "5"])

        r = 0
        while r < 6:
            t.add_row([str(r)] + b[r])
            r += 1

        print(t.draw())
        print()
