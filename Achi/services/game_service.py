import random
from Achi.domain.board import Board
from Achi.domain.game_state import GameState


class GameService:
    """
    Game logic for Achi:
      - placement phase: each player places 4 pieces total
      - movement phase: move one piece to adjacent empty (8-neighbour)
    """

    def __init__(self, save_repo):
        self._save_repo = save_repo
        self._state = None

    def new_game(self):
        """Start a new game with empty board, placement phase, X starts."""
        self._state = GameState(Board(), "placement", "X")

    def load_game(self, filename):
        """Load a saved game."""
        self._state = self._save_repo.load(filename)

    def save_game(self, filename):
        """Save current game."""
        self._save_repo.save(filename, self._state)

    def state(self):
        """Return current GameState."""
        return self._state

    # ---------------- common helpers ----------------

    def is_finished(self):
        """Return True if someone already won."""
        b = self._state.board()
        return b.is_win("X") or b.is_win("O")

    def winner(self):
        """Return 'X' or 'O' if winner exists, else None."""
        b = self._state.board()
        if b.is_win("X"):
            return "X"
        if b.is_win("O"):
            return "O"
        return None

    def _switch_turn(self):
        """Switch turn X <-> O."""
        if self._state.turn() == "X":
            self._state.set_turn("O")
        else:
            self._state.set_turn("X")

    def _maybe_switch_to_movement(self):
        """
        Switch to movement phase if both players placed 4 pieces and no one won.
        """
        b = self._state.board()
        if b.count_pieces("X") == 4 and b.count_pieces("O") == 4:
            self._state.set_phase("movement")

    # ---------------- placement ----------------

    def human_place(self, r, c):
        """
        Human places an 'X' at (r,c).
        Valid only in placement phase and when it's X's turn.
        """
        if self._state.phase() != "placement":
            raise ValueError("Not in placement phase")
        if self._state.turn() != "X":
            raise ValueError("Not your turn")
        b = self._state.board()
        if not b.inside(r, c):
            raise ValueError("Outside board")
        if not b.empty(r, c):
            raise ValueError("Cell not empty")
        if b.count_pieces("X") >= 4:
            raise ValueError("You already placed 4 pieces")

        b.set(r, c, "X")

        # if human wins, game ends
        if b.is_win("X"):
            return

        self._switch_turn()
        self._maybe_switch_to_movement()

    def computer_place(self):
        """
        Computer places an 'O' in placement phase.
        Rule: it must not allow the human to win during placement.
        So it blocks any immediate winning placement for X (if exists).
        Otherwise, random empty.
        """
        if self._state.phase() != "placement":
            return
        if self._state.turn() != "O":
            return

        b = self._state.board()
        if b.count_pieces("O") >= 4:
            # no more placements for O (should not happen often, but safe)
            self._switch_turn()
            self._maybe_switch_to_movement()
            return

        empties = b.empty_cells()

        # 1) block human immediate win: if X could place somewhere and win, put O there
        i = 0
        while i < len(empties):
            r, c = empties[i]
            nb = b.copy()
            nb.set(r, c, "X")
            if nb.is_win("X"):
                b.set(r, c, "O")
                if b.is_win("O"):
                    return
                self._switch_turn()
                self._maybe_switch_to_movement()
                return
            i += 1

        # 2) otherwise random
        idx = random.randint(0, len(empties) - 1)
        rr, cc = empties[idx]
        b.set(rr, cc, "O")

        if b.is_win("O"):
            return

        self._switch_turn()
        self._maybe_switch_to_movement()

    # ---------------- movement ----------------

    def _adjacent(self, r1, c1, r2, c2):
        """
        Return True if (r2,c2) is adjacent to (r1,c1) (row/col/diag by 1).
        """
        dr = r2 - r1
        dc = c2 - c1
        if dr < 0:
            dr = -dr
        if dc < 0:
            dc = -dc
        if dr == 0 and dc == 0:
            return False
        return dr <= 1 and dc <= 1

    def human_move(self, r1, c1, r2, c2):
        """
        Human moves an 'X' from (r1,c1) to (r2,c2).
        Valid only in movement phase and X's turn.
        """
        if self._state.phase() != "movement":
            raise ValueError("Not in movement phase")
        if self._state.turn() != "X":
            raise ValueError("Not your turn")

        b = self._state.board()
        if not b.inside(r1, c1) or not b.inside(r2, c2):
            raise ValueError("Outside board")
        if b.get(r1, c1) != "X":
            raise ValueError("Source is not your piece")
        if not b.empty(r2, c2):
            raise ValueError("Destination not empty")
        if not self._adjacent(r1, c1, r2, c2):
            raise ValueError("Move must be to adjacent cell")

        b.set(r1, c1, ".")
        b.set(r2, c2, "X")

        if b.is_win("X"):
            return

        self._switch_turn()

    def computer_move(self):
        """
        Computer move in movement phase.
        It may move randomly, BUT if it has an instant winning move, it must do it.
        """
        if self._state.phase() != "movement":
            return
        if self._state.turn() != "O":
            return

        b = self._state.board()

        # build all legal moves for O
        moves = []
        r = 0
        while r < 3:
            c = 0
            while c < 3:
                if b.get(r, c) == "O":
                    rr = r - 1
                    while rr <= r + 1:
                        cc = c - 1
                        while cc <= c + 1:
                            if b.inside(rr, cc) and b.empty(rr, cc) and self._adjacent(r, c, rr, cc):
                                moves.append((r, c, rr, cc))
                            cc += 1
                        rr += 1
                c += 1
            r += 1

        if len(moves) == 0:
            # no move (should be rare). Just switch.
            self._switch_turn()
            return

        # 1) instant win move
        i = 0
        while i < len(moves):
            r1, c1, r2, c2 = moves[i]
            nb = b.copy()
            nb.set(r1, c1, ".")
            nb.set(r2, c2, "O")
            if nb.is_win("O"):
                b.set(r1, c1, ".")
                b.set(r2, c2, "O")
                return
            i += 1

        # 2) random move
        idx = random.randint(0, len(moves) - 1)
        r1, c1, r2, c2 = moves[idx]
        b.set(r1, c1, ".")
        b.set(r2, c2, "O")

        if b.is_win("O"):
            return

        self._switch_turn()
