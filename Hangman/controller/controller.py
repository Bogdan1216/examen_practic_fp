import random

class ControllerError(Exception):
    pass

class Controller:
    def __init__(self,repository):
        self._repository=repository

    def return_all(self):
        return self._repository.get_all()

    def validate_sentence(self,sentence):
        '''
        This function validates a sentence
        Each sentence must have at least one word
        Every word must have at least 3 letters
        :param sentence:
        :return:
        '''
        if sentence == "":
            raise ControllerError(" Each sentence must have at least one word")

        parts=sentence.split()
        words=[]
        for p in parts :
            if p != "":
                words.append(p)

        if len(words) == 0:
            raise ControllerError("Sentence must have at least one word")

        for w in words:
            if len(w) < 3:
                raise ControllerError("Every word must have at least 3 letters")


    def add(self,sentence):
        """
        Adds a new sentence after validation
        :param sentence:
        :return:
        """
        sentence=sentence.strip()
        self.validate_sentence(sentence)
        self._repository.add(sentence)


    def choose_sentence(self):
        sentences=self.return_all()

        if len(sentences)== 0:
            raise ControllerError("No sentences available")

        return random.choice(sentences)

