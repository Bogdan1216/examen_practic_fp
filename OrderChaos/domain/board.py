class Board:
    def __init__(self):
        self._size = 6
        self._data = []
        r = 0
        while r < self._size:
            row = []
            c = 0
            while c < self._size:
                row.append(".")
                c += 1
            self._data.append(row)
            r += 1

    def all(self):
        return self._data

    def is_empty(self, r, c):
        return self._data[r][c] == "."

    def set(self, r, c, symbol):
        self._data[r][c] = symbol

    def is_full(self):
        r = 0
        while r < 6:
            c = 0
            while c < 6:
                if self._data[r][c] == ".":
                    return False
                c += 1
            r += 1
        return True
