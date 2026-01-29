class Board:
    """
    8x8 board for Conway's Game of Life.
    '.' = dead cell
    'X' = live cell
    """

    def __init__(self, n=8):
        """
        Create an n x n board, initially empty.
        """
        self._n = n
        self._cells = []
        r = 0
        while r < n:
            row = []
            c = 0
            while c < n:
                row.append(".")
                c += 1
            self._cells.append(row)
            r += 1

    def size(self):
        """Return board size n."""
        return self._n

    def inside(self, x, y):
        """Return True if (x,y) is inside the board."""
        return 0 <= x < self._n and 0 <= y < self._n

    def get(self, x, y):
        """Get cell at (x,y)."""
        return self._cells[x][y]

    def set(self, x, y, value):
        """Set cell at (x,y) to value '.' or 'X'."""
        self._cells[x][y] = value

    def is_alive(self, x, y):
        """Return True if cell at (x,y) is alive."""
        return self._cells[x][y] == "X"

    def all(self):
        """Return internal matrix of cells."""
        return self._cells

    def copy(self):
        """
        Return a deep copy of the board (new Board with same cells).
        """
        b = Board(self._n)
        x = 0
        while x < self._n:
            y = 0
            while y < self._n:
                b.set(x, y, self.get(x, y))
                y += 1
            x += 1
        return b
