class Game:

    def __init__(self, original_sentence, scrambled_sentence):
        self._original = original_sentence
        self._current = scrambled_sentence
        self._score = self._compute_initial_score()

    def _compute_initial_score(self):
        """
        Compute initial score as number of letters (excluding spaces).
        :return: integer
        """
        count = 0
        for ch in self._original:
            if ch != ' ':
                count += 1
        return count

    def get_current(self):
        return self._current

    def get_original(self):
        return self._original

    def get_score(self):
        return self._score

    def decrease_score(self):
        self._score -= 1

    def set_current(self, new_sentence):
        self._current = new_sentence

    def is_won(self):
        """
        Check if game is won.
        """
        return self._current == self._original
