from Achi.domain.board import Board
from Achi.domain.game_state import GameState


class SaveRepo:
    """
    Save/load game state to/from file.
    Simple text format:

    line1: phase
    line2: turn
    line3-5: 3 rows of board as 3 chars each (e.g. .XO)
    """

    def save(self, filename, state):
        """
        Save given GameState to filename.
        """
        f = open(filename, "w", encoding="utf-8")
        f.write(state.phase() + "\n")
        f.write(state.turn() + "\n")
        b = state.board().all()
        r = 0
        while r < 3:
            f.write(b[r][0] + b[r][1] + b[r][2] + "\n")
            r += 1
        f.close()

    def load(self, filename):
        """
        Load GameState from filename.
        Raises ValueError if file missing/corrupted.
        """
        try:
            f = open(filename, "r", encoding="utf-8")
        except OSError:
            raise ValueError("Cannot open save file")

        lines = f.readlines()
        f.close()

        if len(lines) < 5:
            raise ValueError("Corrupted save file")

        phase = lines[0].strip()
        turn = lines[1].strip()

        if phase != "placement" and phase != "movement":
            raise ValueError("Corrupted save file")
        if turn != "X" and turn != "O":
            raise ValueError("Corrupted save file")

        b = Board()
        r = 0
        while r < 3:
            row = lines[2 + r].strip()
            if len(row) != 3:
                raise ValueError("Corrupted save file")
            c = 0
            while c < 3:
                ch = row[c]
                if ch != "." and ch != "X" and ch != "O":
                    raise ValueError("Corrupted save file")
                b.set(r, c, ch)
                c += 1
            r += 1

        return GameState(b, phase, turn)
