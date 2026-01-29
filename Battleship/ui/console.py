from texttable import Texttable


class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        print("Battleship 6x6")
        print("Commands and formats:")
        print(" ship <C1L1C2L2C3L3>    e.g. ship C3D3E3 or ship A0A1A2")
        print(" start")
        print(" attack <square>       e.g. attack E4")
        print(" cheat")
        print(" exit")
        print()

        while True:
            cmd = input(">").strip()
            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                return

            try:
                # ship
                if cmd.startswith("ship "):
                    parts = cmd.split()
                    if len(parts) != 2:
                        raise ValueError("Use: ship <C1L1C2L2C3L3>")

                    s = parts[1].strip()
                    if len(s) != 6:
                        raise ValueError("Ship must have 6 chars (e.g. C3D3E3)")

                    cells = []
                    i = 0
                    while i < 3:
                        r, c = self._parse_square(s[i * 2] + s[i * 2 + 1])
                        cells.append((r, c))
                        i += 1

                    self._service.place_player_ship(cells)
                    print("Ship placed.")
                    self._draw_boards()
                    continue

                # start
                if cmd == "start":
                    self._service.start_game()
                    print("Game started!")
                    self._draw_boards()
                    continue

                # attack
                if cmd.startswith("attack "):
                    if not self._service.started():
                        raise ValueError("Use start after placing 2 ships")

                    parts = cmd.split()
                    if len(parts) != 2:
                        raise ValueError("Use: attack <square> (e.g. attack E4)")

                    r, c = self._parse_square(parts[1])

                    hit = self._service.player_attack(r, c)
                    if hit:
                        print("Player hits!")
                    else:
                        print("Player misses!")

                    if self._service.player_won():
                        self._draw_boards()
                        print("You won!")
                        continue

                    rr, cc, chit = self._service.computer_attack()
                    if chit:
                        print("Computer hits", self._format_square(rr, cc))
                    else:
                        print("Computer misses", self._format_square(rr, cc))

                    self._draw_boards()

                    if self._service.player_lost():
                        print("You lost!")
                    continue

                # cheat
                if cmd == "cheat":
                    if not self._service.started():
                        raise ValueError("Game not started")
                    cells = self._service.get_computer_ships_cells()
                    print("Computer ships (cheat):")
                    self._draw_cheat(cells)
                    continue

                print("Error: unknown command")

            except ValueError as e:
                print("Error:", e)

    def _parse_square(self, text):
        """
        Parse 'E4' into (r,c).
        Columns A-F, rows 0-5.
        """
        if len(text) != 2:
            raise ValueError("Square must be like E4")

        col = text[0]
        row_ch = text[1]

        if col >= "a" and col <= "f":
            col = chr(ord(col) - 32)

        if col < "A" or col > "F":
            raise ValueError("Column must be A-F")
        if row_ch < "0" or row_ch > "5":
            raise ValueError("Row must be 0-5")

        r = ord(row_ch) - ord("0")
        c = ord(col) - ord("A")
        return (r, c)

    def _format_square(self, r, c):
        """Convert (r,c) -> 'E4'."""
        return chr(ord("A") + c) + chr(ord("0") + r)

    def _draw_boards(self):
        """
        Draw player board + targeting board with Texttable.
        """
        pb = self._service.player_board()
        tb = self._service.targeting_board()

        print("\nPlayer board:")
        self._draw_player(pb)

        print("Targeting board:")
        self._draw_target(tb)
        print()

    def _draw_player(self, board):
        t = Texttable()
        t.header([" "] + ["A", "B", "C", "D", "E", "F"])

        r = 0
        while r < 6:
            row = [str(r)]
            c = 0
            while c < 6:
                ch = "."
                if board.was_shot(r, c):
                    ch = board.shots()[r][c]
                else:
                    if board.is_ship_cell(r, c):
                        ch = "+"
                row.append(ch)
                c += 1
            t.add_row(row)
            r += 1

        print(t.draw())

    def _draw_target(self, board):
        t = Texttable()
        t.header([" "] + ["A", "B", "C", "D", "E", "F"])

        r = 0
        while r < 6:
            row = [str(r)]
            c = 0
            while c < 6:
                row.append(board.shots()[r][c])
                c += 1
            t.add_row(row)
            r += 1

        print(t.draw())

    def _draw_cheat(self, ship_cells):
        t = Texttable()
        t.header([" "] + ["A", "B", "C", "D", "E", "F"])

        r = 0
        while r < 6:
            row = [str(r)]
            c = 0
            while c < 6:
                ch = "."
                i = 0
                while i < len(ship_cells):
                    if ship_cells[i] == (r, c):
                        ch = "+"
                    i += 1
                row.append(ch)
                c += 1
            t.add_row(row)
            r += 1

        print(t.draw())
