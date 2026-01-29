import random
from Scramble.domain.game import Game

class GameService:


    def __init__(self, repository):
        self._repo = repository
        self._undo_stack = []

    def start_game(self):
        """
        Create and return a new game.
        """
        sentence = self._repo.get_random_sentence()
        scrambled = self._scramble_sentence(sentence)
        return Game(sentence, scrambled)

    def _scramble_sentence(self, sentence):
        """
        Scramble each word except first and last letter.
        """
        words = sentence.split(' ')
        result = []

        for word in words:
            if len(word) <= 2:
                result.append(word)
            else:
                middle = list(word[1:-1])
                random.shuffle(middle)
                new_word = word[0]
                for ch in middle:
                    new_word += ch
                new_word += word[-1]
                result.append(new_word)

        return ' '.join(result)

    def swap_letters(self, game, w1, l1, w2, l2):
        """
        Swap letters inside the game sentence.
        Raises ValueError on invalid indices.
        """
        words = game.get_current().split(' ')

        if w1 < 0 or w1 >= len(words) or w2 < 0 or w2 >= len(words):
            raise ValueError("Invalid word index")

        if l1 == 0 or l1 == len(words[w1]) - 1:
            raise ValueError("Cannot swap first or last letter")

        if l2 == 0 or l2 == len(words[w2]) - 1:
            raise ValueError("Cannot swap first or last letter")

        self._undo_stack.append(game.get_current())

        w1_list = list(words[w1])
        w2_list = list(words[w2])

        temp = w1_list[l1]
        w1_list[l1] = w2_list[l2]
        w2_list[l2] = temp

        words[w1] = ''.join(w1_list)
        words[w2] = ''.join(w2_list)

        game.set_current(' '.join(words))
        game.decrease_score()

    def undo(self, game):
        """
        Undo last swap.
        """
        if len(self._undo_stack) == 0:
            return

        previous_state = self._undo_stack.pop()
        game.set_current(previous_state)

