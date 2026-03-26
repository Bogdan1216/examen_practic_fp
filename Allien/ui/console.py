from texttable import Texttable


class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        self._service.start_game()

        print("Alien Defence (7x7)")
        print("Commands and formats:")
        print(" fire <coord>    e.g. fire G1")
        print(" cheat")
        print(" exit")
        print()

        while True:
            self._draw()

            if self._service.is_game_over():
                if self._service.is_win():
                    print("You won! All alien ships destroyed.")
                else:
                    print("You lost! An alien ship reached Earth.")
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
            if len(parts) != 2 or parts[0] != "fire":
                print("Error: Use fire <coord>")
                continue

            try:
                r, c = self._parse_coord(parts[1])
                hit = self._service.fire(r, c)
                if hit:
                    print("Hit! Alien ship destroyed.")
                else:
                    print("Miss.")
            except ValueError as e:
                print("Error:", e)
            except Exception:
                print("Error: invalid input")

    def _parse_coord(self, s):
        """
        Convert 'G1' to (r,c) with:
          columns A-G
          rows 1-7
        """
        if len(s) < 2:
            raise ValueError("Invalid coordinate")

        col_ch = s[0]
        row_str = s[1:]

        if col_ch >= "a" and col_ch <= "g":
            col_ch = chr(ord(col_ch) - 32)

        if col_ch < "A" or col_ch > "G":
            raise ValueError("Column must be A-G")

        try:
            row = int(row_str)
        except ValueError:
            raise ValueError("Row must be 1-7")

        if row < 1 or row > 7:
            raise ValueError("Row must be 1-7")

        c = ord(col_ch) - ord("A")
        r = row - 1
        return (r, c)

    def _draw(self):
        view = self._service.get_view()

        t = Texttable()
        t.set_deco(Texttable.HEADER | Texttable.VLINES | Texttable.HLINES)

        t.header([" "] + ["A", "B", "C", "D", "E", "F", "G"])

        r = 0
        while r < 7:
            row = [str(r + 1)]
            c = 0
            while c < 7:
                row.append(view[r][c])
                c += 1
            t.add_row(row)
            r += 1

        print(t.draw())
        print("Ships left:", self._service.ships_left())
        print()
