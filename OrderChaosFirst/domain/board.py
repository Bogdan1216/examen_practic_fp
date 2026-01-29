class Board:

    def __init__(self):
        self._n = 6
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

    def get(self, r, c):
        return self._data[r][c]

    def set(self, r, c, sym):
        self._data[r][c] = sym

    def is_empty(self, r, c):
        return self._data[r][c] == "."

    def is_full(self):
        r = 0
        while r < self._n:
            c = 0
            while c < self._n:
                if self._data[r][c] == ".":
                    return False
                c += 1
            r += 1
        return True

    def all(self):
        return self._data
