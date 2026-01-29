class StateRepo:
    """
    In memory repository for the current game state.
    """

    def __init__(self):
        self._state = None

    def set_state(self, state):
        self._state = state

    def get_state(self):
        return self._state
