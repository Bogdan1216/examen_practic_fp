from texttable import Texttable

class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        self._service.start_game()

        print("Stellar Journey")
        print("Commands:")
        print(" warp <coord>")
        print(" fire <coord>")
        print(" cheat")
        print(" exit")

        while True:
            self._draw()

            if self._service.is_game_over():
                if self._service.is_win():
                    print("You won! All enemy ships destroyed.")
                else:
                    print("Game over! Endeavour was destroyed.")
                return

            cmd = input(">").strip()

            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                return

            if cmd == "cheat":
                self._service.cheat()
                continue

            parts = cmd.split()
            if len(parts) != 2:
                print("Error: invalid command format")
                continue

            action = parts[0]
            coord = parts[1]

            try:
                r, c = self._parse_coord(coord)
            except ValueError as e:
                print("Error:", e)
                continue

            try:
                if action == "warp":
                    self._service.warp(r, c)
                elif action == "fire":
                    self._service.fire(r, c)
                else:
                    print("Error: unknown command")
            except ValueError as e:
                print("Error:", e)

    def _parse_coord(self, s):
        """
        Convert 'G5' -> (6,4)
        Accepts lowercase too.
        """
        if len(s) < 2:
            raise ValueError("Invalid coordinate")

        row_ch = s[0]
        col_str = s[1:]

        if row_ch >= "a" and row_ch <= "h":
            row_ch = chr(ord(row_ch) - 32)

        if row_ch < "A" or row_ch > "H":
            raise ValueError("Row must be A-H")

        try:
            col = int(col_str)
        except ValueError:
            raise ValueError("Column must be 1-8")

        if col < 1 or col > 8:
            raise ValueError("Column must be 1-8")

        row = ord(row_ch) - ord("A")
        col = col - 1
        return row, col

    def _draw(self):
        view = self._service.get_visible_view()
        t = Texttable()

        t.header([" ", "1", "2", "3", "4", "5", "6", "7", "8"])

        r = 0
        while r < 8:
            t.add_row([chr(ord("A") + r)] + view[r])
            r += 1

        print(t.draw())

