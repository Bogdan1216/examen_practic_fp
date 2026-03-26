class Grid:
    """
    7x7 grid for the game.
    Cells can contain:
      '.' empty
      'E' Earth (fixed at center)
      '*' asteroid
      '-' fired/blocked
      'X' alien ship (hidden from player unless cheat)
    """

    def __init__(self, size):
        """Create size x size grid filled with '.'."""
        self._size = size
        self._cells = []
        r = 0
        while r < size:
            row = []
            c = 0
            while c < size:
                row.append(".")
                c += 1
            self._cells.append(row)
            r += 1

    def size(self):
        """Return grid size."""
        return self._size

    def inside(self, r, c):
        """Return True if (r,c) is inside grid."""
        return 0 <= r < self._size and 0 <= c < self._size

    def get(self, r, c):
        """Return value at (r,c)."""
        return self._cells[r][c]

    def set(self, r, c, val):
        """Set value at (r,c) to val."""
        self._cells[r][c] = val

    def all(self):
        """Return internal matrix."""
        return self._cells

    def is_empty(self, r, c):
        """Return True if cell is '.'."""
        return self._cells[r][c] == "."
