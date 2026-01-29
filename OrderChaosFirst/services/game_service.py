from OrderChaosFirst.domain.board import Board

class GameService:

    def __init__(self):
        self._board = Board()
        self._turn = "Order"   # "Order" or "Chaos"
        self._game_over = False
        self._winner = None

    def get_board(self):
        return self._board

    def get_turn(self):
        return self._turn

    def is_game_over(self):
        return self._game_over

    def get_winner(self):
        return self._winner

    def make_move(self, r, c, sym):
        """
        Place a symbol on the board if valid.
        :raises ValueError: if move is illegal
        """
        if self._game_over:
            raise ValueError("Game is finished")

        if not self._valid_move(r, c, sym):
            raise ValueError("Illegal move")

        self._board.set(r, c, sym)

        if self._check_five():
            self._game_over = True
            self._winner = "Order"
            return

        if self._board.is_full():
            self._game_over = True
            self._winner = "Chaos"
            return

        # switch turn
        if self._turn == "Order":
            self._turn = "Chaos"
        else:
            self._turn = "Order"

    def _valid_move(self, r, c, sym):
        if r < 0 or r >= 6 or c < 0 or c >= 6:
            return False
        if sym != "X" and sym != "O":
            return False
        if not self._board.is_empty(r, c):
            return False
        return True

    def _check_five(self):
        """
        Check if there are 5 same symbols consecutive in row/col/diag.
        """
        b = self._board.all()

        # rows: start col 0..1
        r = 0
        while r < 6:
            c = 0
            while c <= 1:
                s = b[r][c]
                if s != ".":
                    ok = True
                    k = 0
                    while k < 5:
                        if b[r][c + k] != s:
                            ok = False
                        k += 1
                    if ok:
                        return True
                c += 1
            r += 1

        # cols: start row 0..1
        c = 0
        while c < 6:
            r = 0
            while r <= 1:
                s = b[r][c]
                if s != ".":
                    ok = True
                    k = 0
                    while k < 5:
                        if b[r + k][c] != s:
                            ok = False
                        k += 1
                    if ok:
                        return True
                r += 1
            c += 1

        # diag down-right: start (0..1, 0..1)
        r = 0
        while r <= 1:
            c = 0
            while c <= 1:
                s = b[r][c]
                if s != ".":
                    ok = True
                    k = 0
                    while k < 5:
                        if b[r + k][c + k] != s:
                            ok = False
                        k += 1
                    if ok:
                        return True
                c += 1
            r += 1

        # diag down-left: start (0..1, 4..5)
        r = 0
        while r <= 1:
            c = 4
            while c <= 5:
                s = b[r][c]
                if s != ".":
                    ok = True
                    k = 0
                    while k < 5:
                        if b[r + k][c - k] != s:
                            ok = False
                        k += 1
                    if ok:
                        return True
                c += 1
            r += 1

        return False