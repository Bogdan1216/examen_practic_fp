from texttable import Texttable


class Console:
    def __init__(self, service):
        """
        service: GameService
        """
        self._service = service

    def run(self):
        self._service.start()

        print("Game of Life (8x8)")
        print("Commands and formats:")
        print(" place <pattern> <x,y>      e.g. place blinker 2,2")
        print(" tick [n]                  e.g. tick or tick 99")
        print(" save <filename>           e.g. save state.txt")
        print(" load <filename>           e.g. load state.txt")
        print(" patterns                  show available patterns")
        print(" exit")
        print()

        while True:
            self._draw()

            cmd = input(">").strip()
            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                return

            if cmd == "patterns":
                print("Patterns:", ", ".join(self._service.pattern_names()))
                print()
                continue

            parts = cmd.split()

            try:
                if parts[0] == "place":
                    self._handle_place(parts)
                elif parts[0] == "tick":
                    self._handle_tick(parts)
                elif parts[0] == "save":
                    self._handle_save(parts)
                elif parts[0] == "load":
                    self._handle_load(parts)
                else:
                    print("Error: unknown command")
            except ValueError as e:
                print("Error:", e)

            print()

    def _handle_place(self, parts):
        """
        place <pattern> <x,y>
        """
        if len(parts) != 3:
            raise ValueError("Use: place <pattern> <x,y>")

        pattern = parts[1]
        x, y = self._parse_xy(parts[2])
        self._service.place(pattern, x, y)

    def _handle_tick(self, parts):
        """
         tick [n]
        """
        if len(parts) == 1:
            self._service.tick(1)
            return

        if len(parts) == 2:
            try:
                n = int(parts[1])
            except ValueError:
                raise ValueError("n must be an integer")
            self._service.tick(n)
            return

        raise ValueError("Use: tick [n]")

    def _handle_save(self, parts):
        """
        save <filename>
        """
        if len(parts) != 2:
            raise ValueError("Use: save <filename>")
        self._service.save(parts[1])

    def _handle_load(self, parts):
        """
         load <filename>
        """
        if len(parts) != 2:
            raise ValueError("Use: load <filename>")
        self._service.load(parts[1])

    def _parse_xy(self, text):
        """
        Parse 'x,y' into two integers.
        """
        if "," not in text:
            raise ValueError("Coordinates must be in form x,y")

        parts = text.split(",")
        if len(parts) != 2:
            raise ValueError("Coordinates must be in form x,y")

        try:
            x = int(parts[0])
            y = int(parts[1])
        except ValueError:
            raise ValueError("Coordinates must be integers")

        return x, y

    def _draw(self):
        """
        Draw board using Texttable.
        """
        b = self._service.get_board().all()

        t = Texttable()
        t.header([" "] + ["0", "1", "2", "3", "4", "5", "6", "7"])

        r = 0
        while r < 8:
            t.add_row([str(r)] + b[r])
            r += 1

        print(t.draw())
