class Board:
    """
    3x3 board for Achi.
    Cells contain: '.', 'X', 'O'
    """

    def __init__(self):
        """Create empty 3x3 board."""
        self._cells = []
        r = 0
        while r < 3:
            row = []
            c = 0
            while c < 3:
                row.append(".")
                c += 1
            self._cells.append(row)
            r += 1

    def all(self):
        """Return internal matrix (3x3)."""
        return self._cells

    def inside(self, r, c):
        """Return True if (r,c) in 0..2."""
        return 0 <= r < 3 and 0 <= c < 3

    def get(self, r, c):
        """Return cell value at (r,c)."""
        return self._cells[r][c]

    def set(self, r, c, val):
        """Set cell value at (r,c) to val."""
        self._cells[r][c] = val

    def empty(self, r, c):
        """Return True if cell is empty '.'."""
        return self._cells[r][c] == "."

    def count_pieces(self, sym):
        """Count how many pieces of symbol sym are on board."""
        cnt = 0
        r = 0
        while r < 3:
            c = 0
            while c < 3:
                if self._cells[r][c] == sym:
                    cnt += 1
                c += 1
            r += 1
        return cnt

    def empty_cells(self):
        """Return list of empty positions [(r,c), ...]."""
        result = []
        r = 0
        while r < 3:
            c = 0
            while c < 3:
                if self._cells[r][c] == ".":
                    result.append((r, c))
                c += 1
            r += 1
        return result

    def is_win(self, sym):
        """
        Return True if sym has 3 in a row/col/diag.
        """
        b = self._cells

        # rows
        r = 0
        while r < 3:
            if b[r][0] == sym and b[r][1] == sym and b[r][2] == sym:
                return True
            r += 1

        # cols
        c = 0
        while c < 3:
            if b[0][c] == sym and b[1][c] == sym and b[2][c] == sym:
                return True
            c += 1

        # diagonals
        if b[0][0] == sym and b[1][1] == sym and b[2][2] == sym:
            return True
        if b[0][2] == sym and b[1][1] == sym and b[2][0] == sym:
            return True

        return False

    def copy(self):
        """
        Return a deep copy of the board (new Board with same cells).
        """
        nb = Board()
        r = 0
        while r < 3:
            c = 0
            while c < 3:
                nb.set(r, c, self.get(r, c))
                c += 1
            r += 1
        return nb
