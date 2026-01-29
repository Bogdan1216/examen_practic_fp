from texttable import Texttable


class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        print("Achi (3x3)")
        print("At start you must choose:")
        print(" new")
        print(" load <filename>")
        print()

        while True:
            cmd = input(">").strip()
            if cmd == "":
                print("Error: empty command")
                continue

            parts = cmd.split()
            try:
                if parts[0] == "new" and len(parts) == 1:
                    self._service.new_game()
                    break
                if parts[0] == "load" and len(parts) == 2:
                    self._service.load_game(parts[1])
                    break
                print("Error: use 'new' or 'load <filename>'")
            except ValueError as e:
                print("Error:", e)

        print("\nCommands:")
        print(" placement phase:  place <r> <c>")
        print(" movement phase:   move <r1> <c1> <r2> <c2>")
        print(" save <filename>")
        print(" exit\n")

        while True:
            self._draw()

            if self._service.is_finished():
                w = self._service.winner()
                print("Game over! Winner:", w)
                return

            st = self._service.state()
            print("Phase:", st.phase(), "| Turn:", st.turn())

            cmd = input(">").strip()
            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                return

            parts = cmd.split()

            try:
                if parts[0] == "save" and len(parts) == 2:
                    self._service.save_game(parts[1])
                    print("Saved.")
                    continue

                if st.phase() == "placement":
                    if parts[0] != "place" or len(parts) != 3:
                        print("Error: Use place <r> <c>")
                        continue

                    r = int(parts[1])
                    c = int(parts[2])

                    self._service.human_place(r, c)
                    if self._service.is_finished():
                        continue

                    # computer replies
                    self._service.computer_place()
                    continue

                # movement
                if st.phase() == "movement":
                    if parts[0] != "move" or len(parts) != 5:
                        print("Error: Use move <r1> <c1> <r2> <c2>")
                        continue

                    r1 = int(parts[1])
                    c1 = int(parts[2])
                    r2 = int(parts[3])
                    c2 = int(parts[4])

                    self._service.human_move(r1, c1, r2, c2)
                    if self._service.is_finished():
                        continue

                    self._service.computer_move()
                    continue

            except ValueError as e:
                print("Error:", e)
            except Exception:
                # safety: UI should not crash
                print("Error: invalid input")

    def _draw(self):
        b = self._service.state().board().all()

        t = Texttable()
        t.header([" "] + ["0", "1", "2"])

        r = 0
        while r < 3:
            row = [str(r)]
            c = 0
            while c < 3:
                row.append(b[r][c])
                c += 1
            t.add_row(row)
            r += 1

        print(t.draw())
        print()
