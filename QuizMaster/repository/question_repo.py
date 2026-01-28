from QuizMaster.domain.question import Question

class RepositoryError(Exception):
    pass

class QuestionRepository:
    def __init__(self,master_file:str):
        self._file=master_file
        self._questions=[]
        self.load()

    def load(self):
        '''
        This functions
        :return:
        '''
        self._questions=[]
        try:
            with open(self._file,"r") as f:
                for line in f:
                    line=line.strip()
                    if line== "":
                        continue
                    q=Question.from_line(line)
                    self._questions.append(q)
        except FileNotFoundError:

            with open (self._file,"w") as _:
                pass
            self._questions=[]


    def get_all(self):
        '''
        This function returns a copy of the question list
        :return:
        '''
        return list(self._questions)

    def exists_id(self,qid:int) -> bool:
        '''
        This function checks if an id exists
        :param qid:
        :return:
        '''
        for q in self._questions:
            if q.id==qid:
                return True
        return False

    def add_question(self,question : Question):
        '''
        This function adds a question to the file
        :param question:
        :return:
        '''
        if self.exists_id(question.id):
            raise RepositoryError("Question id already exists!")

        self._questions.append(question)
        with open(self._file,"a") as f:
            f.write(question.to_line() + "\n")




