class Pattern:
    """
    A cell pattern that can be placed on the board.
    Cells are stored as a list of strings containing 'X' and '.'.
    """

    def __init__(self, name, width, height, rows):
        """
        Create a pattern.

        name: string
        width: int
        height: int
        rows: list of strings length=height, each string length=width
        """
        self._name = name
        self._w = width
        self._h = height
        self._rows = rows

    def name(self):
        """Return pattern name."""
        return self._name

    def width(self):
        """Return pattern width."""
        return self._w

    def height(self):
        """Return pattern height."""
        return self._h

    def rows(self):
        """Return pattern rows (list of strings)."""
        return self._rows
