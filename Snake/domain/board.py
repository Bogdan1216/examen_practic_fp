class Board:
    """
    NxN game board.
    """

    def __init__(self, size):
        self._size = size
        self._apples = []

    def get_size(self):
        return self._size

    def get_apples(self):
        return self._apples[:]

    def add_apple(self, pos):
        self._apples.append(pos)

    def remove_apple(self, pos):
        self._apples.remove(pos)

    def inside(self, pos):
        """
        Check if position is inside the board.
        """
        return 0 <= pos[0] < self._size and 0 <= pos[1] < self._size
