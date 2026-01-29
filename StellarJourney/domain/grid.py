class Grid:
    """
    8x8 grid.
    '.' empty
    '*' star
    'E' player
    'B' enemy
    """

    def __init__(self):
        self._n = 8
        self._data = []
        r = 0
        while r < self._n:
            row = []
            c = 0
            while c < self._n:
                row.append(".")
                c += 1
            self._data.append(row)
            r += 1

    def size(self):
        return self._n

    def inside(self, r, c):
        return 0 <= r < self._n and 0 <= c < self._n

    def get(self, r, c):
        return self._data[r][c]

    def set(self, r, c, value):
        self._data[r][c] = value

    def is_empty(self, r, c):
        return self._data[r][c] == "."

    def all(self):
        return self._data
