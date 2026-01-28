import random
from QuizMaster.domain.question import Question
from QuizMaster.repository.question_repo import RepositoryError

class ControllerError(Exception):
    pass


class Controller:
    def __init__(self,repo):
        self._repo=repo

    def validate_difficulty(self,diff : str):
        diff=diff.lower()
        if diff not in ["easy","medium","hard"]:
            raise ControllerError("Difficulty must be easy/medium/hard!")
        return diff
    def validate_correct(self,correct : str):
        correct=correct.lower()
        if correct not in ["a","b","c"]:
            raise ControllerError("Correct choice must be a/b/c!")
        return correct


    def add_from_cmd(self,cmd : str):
        '''
        This function adds a comand to the master_question.txt file.
        :param cmd:  string
        :return:
        '''
        if not cmd.startswith("add"):
            raise ControllerError("Invalid command!")

        parts_cmd=cmd.split(" ",1)
        rest=parts_cmd[1]#parts[0] = add

        if len(parts_cmd)<2:
            raise ControllerError("Invalid format! Use: add id;text;a;b;c;correct;difficulty")
        rest=rest.strip()

        raw_parts=rest.split(";")
        parts=[]
        for x in raw_parts:
            parts.append(x.strip())

        if len(parts) != 7:
            raise ControllerError("Invalid format! Use: add id;text;a;b;c;correct;difficulty")



        try :
            qid=int(parts[0])
        except ValueError:
            raise ControllerError("Id must be an integer!")


        text=parts[1]
        choice_a=parts[2]
        choice_b = parts[3]
        choice_c = parts[4]
        correct=parts[5].lower()
        difficulty=parts[6].lower()

        if text == "" or choice_a == "" or choice_b == "" or choice_c == "":
            raise  ControllerError("Text/Choices cannot be empty!")


        correct=self.validate_correct(correct)
        difficulty=self.validate_difficulty(difficulty)

        q=Question(qid,text,choice_a,choice_b,choice_c,correct,difficulty)

        try:
            self._repo.add_question(q)
        except RepositoryError as err:
            raise ControllerError(str(err))


    def create_quiz(self,difficulty : str ,number_of_questions : int ,out_file : str):
        '''
        This function creates a set of quizes and saves them in out_file
        :param difficulty: string
        :param number_of_questions: int
        :param out_file: e.g. quiz.txt
        :return:
        '''
        difficulty=self.validate_difficulty(difficulty)

        if number_of_questions <= 0:
            raise ControllerError("Number of questions must be positive!")

        all_q= self._repo.get_all()
        if len(all_q) < number_of_questions:
            raise ControllerError("Not enough questions in master list!")

        need_main=number_of_questions

        intrebari=[]
        for q in all_q:
            if q.difficulty == difficulty:
                intrebari.append(q)

        if len(intrebari)<need_main:
            raise ControllerError("Not enough questions of this difficulty")

        selected=random.sample(intrebari,need_main)
        '''remaining_needed=number_of_questions-need_main
        remaining=[]
        if remaining_needed > 0:
            remaining=[]

        for q in all_q:
            already_selected=False
            for s in selected:
                if s.id==q.id:
                    already_selected=True
                    break
            if not already_selected:
                remaining.append(q)
        if len(remaining)<remaining_needed:
            raise ControllerError("Not enough remaining questions!")

        for q in remaining:
            selected.append(q)'''

        with open(out_file,"w") as f:
            for q in selected:
                f.write(q.to_line() + "\n")



    def compute_points(self,difficulty : str):
        '''
        This function computes the number of points an user gets after solvig a quiz
        :param difficulty: string
        :return:
        '''
        if difficulty == "easy":
            return 1
        if difficulty == "medium":
            return 2
        return 3

    def load_from_file(self, quiz_file : str ):
        questions=[]
        with open(quiz_file,"r") as f:
            for line in f:
                line=line.strip()
                if line=="":
                    continue
                questions.append(Question.from_line(line))
        return questions

