from OrderChaos.domain.board import Board

class GameService:
    def __init__(self):
        self._board = Board()
        self._turn = "Order"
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

    def make_move(self, r, c, symbol):
        if self._game_over:
            raise ValueError("Game is finished")

        if not self._valid_move(r, c, symbol):
            raise ValueError("Invalid move")

        self._board.set(r, c, symbol)

        if self._check_five():
            self._game_over = True
            self._winner = "Order"
            return

        if self._board.is_full():
            self._game_over = True
            self._winner = "Chaos"
            return

        if self._turn == "Order":
            self._turn = "Chaos"
        else:
            self._turn = "Order"

    def _valid_move(self, r, c, symbol):
        if r < 0 or r >= 6 or c < 0 or c >= 6:
            return False
        if symbol != "X" and symbol != "O":
            return False
        if not self._board.is_empty(r, c):
            return False
        return True

    def _check_five(self):
        b = self._board.all()
        directions = [(0,1), (1,0), (1,1), (1,-1)]

        r = 0
        while r < 6:
            c = 0
            while c < 6:
                s = b[r][c]
                if s != ".":
                    d = 0
                    while d < 4:
                        if self._check_dir(b, r, c, s, directions[d]):
                            return True
                        d += 1
                c += 1
            r += 1
        return False

    def _check_dir(self, b, r, c, s, direction):
        dr = direction[0]
        dc = direction[1]

        k = 0
        while k < 5:
            nr = r + dr * k
            nc = c + dc * k

            if nr < 0 or nr >= 6 or nc < 0 or nc >= 6:
                return False
            if b[nr][nc] != s:
                return False
            k += 1

        return True
