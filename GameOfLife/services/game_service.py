from GameOfLife.domain.board import Board


class GameService:

    def __init__(self, pattern_repo, state_repo):
        """
        pattern_repo: PatternRepo
        state_repo: StateRepo
        """
        self._pattern_repo = pattern_repo
        self._state_repo = state_repo
        self._board = Board(8)

    def start(self):
        """
        Load patterns and reset board to empty.
        """
        self._pattern_repo.load()
        self._board = Board(8)

    def get_board(self):
        """
        Return current board.
        """
        return self._board

    def place(self, pattern_name, x, y):
        """
        Place pattern with its upper-left corner at (x,y).

        Rules:
          - pattern must exist
          - live cells cannot go outside board
          - live cells cannot overlap existing live cells
        """
        p = self._pattern_repo.get(pattern_name)
        if p is None:
            raise ValueError("Unknown pattern")

        # validate placement for live cells
        px = 0
        while px < p.height():
            py = 0
            while py < p.width():
                ch = p.rows()[px][py]
                if ch == "X":
                    bx = x + px
                    by = y + py
                    if not self._board.inside(bx, by):
                        raise ValueError("Pattern goes outside board")
                    if self._board.is_alive(bx, by):
                        raise ValueError("Pattern overlaps existing live cells")
                py += 1
            px += 1

        # apply placement
        px = 0
        while px < p.height():
            py = 0
            while py < p.width():
                if p.rows()[px][py] == "X":
                    self._board.set(x + px, y + py, "X")
                py += 1
            px += 1

    def tick(self, n=1):
        """
        Advance the simulation by n generations.
        n must be >= 1.
        """
        if n < 1:
            raise ValueError("n must be >= 1")

        i = 0
        while i < n:
            self._board = self._next_generation(self._board)
            i += 1

    def _next_generation(self, board):
        """
        Compute next generation using Conway rules.
        The update is simultaneous (based on previous board only).
        """
        new_board = Board(board.size())

        x = 0
        while x < board.size():
            y = 0
            while y < board.size():
                alive_neighbors = self._count_alive_neighbors(board, x, y)
                if board.is_alive(x, y):
                    # live cell: survives only with 2 or 3 neighbors
                    if alive_neighbors == 2 or alive_neighbors == 3:
                        new_board.set(x, y, "X")
                    else:
                        new_board.set(x, y, ".")
                else:
                    # dead cell becomes live if exactly 3 neighbors
                    if alive_neighbors == 3:
                        new_board.set(x, y, "X")
                    else:
                        new_board.set(x, y, ".")
                y += 1
            x += 1

        return new_board

    def _count_alive_neighbors(self, board, x, y):
        """
        Count alive neighbors of (x,y) in 8 directions.
        """
        count = 0
        dx = -1
        while dx <= 1:
            dy = -1
            while dy <= 1:
                if dx == 0 and dy == 0:
                    dy += 1
                    continue
                nx = x + dx
                ny = y + dy
                if board.inside(nx, ny):
                    if board.is_alive(nx, ny):
                        count += 1
                dy += 1
            dx += 1
        return count

    def save(self, filename):
        """
        Save current board to file.
        """
        self._state_repo.save(filename, self._board)

    def load(self, filename):
        """
        Load board from file and replace current board.
        """
        self._board = self._state_repo.load(filename)

    def pattern_names(self):
        """
        Return available patterns list.
        """
        return self._pattern_repo.names()
