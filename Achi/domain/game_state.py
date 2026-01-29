class GameState:
    """
    Holds game state:
      - board
      - phase: 'placement' or 'movement'
      - turn: 'X' or 'O' (who moves next)
    """

    def __init__(self, board, phase, turn):
        self._board = board
        self._phase = phase
        self._turn = turn

    def board(self):
        return self._board

    def phase(self):
        return self._phase

    def set_phase(self, phase):
        self._phase = phase

    def turn(self):
        return self._turn

    def set_turn(self, turn):
        self._turn = turn
