class Board:
    """
    6x6 board.
    Stores:
      - ships: list of ships, each ship is list of 3 (r,c) tuples
      - hits/misses: matrix of chars for display
    """

    def __init__(self, size=6):
        """
        Create an empty board of given size.
        """
        self._size = size
        self._ships = []  # each ship: [(r,c),(r,c),(r,c)]
        self._shots = []  # '.' unknown, 'o' miss, 'X' hit
        r = 0
        while r < size:
            row = []
            c = 0
            while c < size:
                row.append(".")
                c += 1
            self._shots.append(row)
            r += 1

    def size(self):
        """Return board size."""
        return self._size

    def ships(self):
        """Return ships list."""
        return self._ships

    def shots(self):
        """Return shots matrix."""
        return self._shots

    def inside(self, r, c):
        """Return True if (r,c) is inside board."""
        return 0 <= r < self._size and 0 <= c < self._size

    def is_ship_cell(self, r, c):
        """
        Return True if (r,c) is occupied by any ship cell.
        """
        i = 0
        while i < len(self._ships):
            ship = self._ships[i]
            j = 0
            while j < len(ship):
                if ship[j] == (r, c):
                    return True
                j += 1
            i += 1
        return False

    def add_ship_fifo(self, ship_cells):
        """
        Add a ship (list of 3 cells).
        If there are already 2 ships, remove the first one (FIFO) and add the new one.
        """
        if len(self._ships) < 2:
            self._ships.append(ship_cells)
        else:
            # replace the first added ship
            self._ships.pop(0)
            self._ships.append(ship_cells)

    def clear_shots(self):
        """
        Reset all shots to '.'.
        """
        r = 0
        while r < self._size:
            c = 0
            while c < self._size:
                self._shots[r][c] = "."
                c += 1
            r += 1

    def was_shot(self, r, c):
        """
        Return True if cell already shot (either hit or miss).
        """
        return self._shots[r][c] != "."

    def apply_shot(self, r, c):
        """
        Apply a shot at (r,c).
        Returns True if hit, False if miss.
        Marks shots matrix with 'X' or 'o'.
        """
        if self.is_ship_cell(r, c):
            self._shots[r][c] = "X"
            return True
        self._shots[r][c] = "o"
        return False

    def all_ship_cells_hit(self):
        """
        Return True if all ship cells are hit ('X').
        """
        i = 0
        while i < len(self._ships):
            ship = self._ships[i]
            j = 0
            while j < len(ship):
                r, c = ship[j]
                if self._shots[r][c] != "X":
                    return False
                j += 1
            i += 1
        return True
