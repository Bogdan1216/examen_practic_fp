import random

class SentenceRepository:
    """
    Manages sentences stored in a text file.
    """

    def __init__(self, filename):
        self._filename = filename

    def get_random_sentence(self):
        """
        Return a random sentence from file.
        :return:
        """
        f = open(self._filename, 'r')
        lines = f.readlines()
        f.close()

        if len(lines) == 0:
            raise ValueError("No sentences available")

        index = random.randint(0, len(lines) - 1)
        return lines[index].strip()
