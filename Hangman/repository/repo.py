class RepositoryError(Exception):
    pass

class SentenceRepository:
    def __init__(self,file_name : str):
         self._file_name=file_name
         self._sentences=[]
         self.load()

    def load(self):
        try:
            with open(self._file_name,"r") as f:
                for line in f:
                    s=line.strip()
                    if s != "":
                        self._sentences.append(s)
        except FileNotFoundError:
            raise  RepositoryError("File not found")


    def get_all(self):
        '''

        :return: list of all sentences
        '''
        return list(self._sentences)

    def add(self,sentence : str):
        '''
        Adds a new sentence
        Raises RepositoryError if duplicate
        :param sentence:
        :return:
        '''

        if sentence in self._sentences:
            raise RepositoryError("Duplicate Sentence.")
        self._sentences.append(sentence)

        with open(self._file_name,"a")as f:
            f.write(sentence + "\n")
