from GameOfLife.domain.board import Board


class StateRepo:
    """
    Saves and loads a board to/from a file.
    File format: 8 lines of 8 characters ('.' or 'X').
    """

    def save(self, filename, board):
        """
        Save board to filename.
        """
        f = open(filename, "w")
        x = 0
        while x < board.size():
            line = ""
            y = 0
            while y < board.size():
                line += board.get(x, y)
                y += 1
            f.write(line + "\n")
            x += 1
        f.close()

    def load(self, filename):
        """
        Load board from filename and return a Board.
        """
        f = open(filename, "r")
        lines = f.read().splitlines()
        f.close()

        if len(lines) != 8:
            raise ValueError("Invalid save file (must have 8 lines)")

        b = Board(8)
        x = 0
        while x < 8:
            if len(lines[x]) != 8:
                raise ValueError("Invalid save file (line length must be 8)")
            y = 0
            while y < 8:
                ch = lines[x][y]
                if ch != "." and ch != "X":
                    raise ValueError("Invalid character in save file")
                b.set(x, y, ch)
                y += 1
            x += 1

        return b
