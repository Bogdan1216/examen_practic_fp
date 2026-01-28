class  Question:
    def __init__(self, qid : int ,text : str ,choice_a :str , choice_b : str ,choice_c : str ,correct : str,difficulty : str  ):
        self._id=qid
        self._text=text
        self._a=choice_a
        self._b=choice_b
        self._c=choice_c
        self._correct=correct
        self._difficulty=difficulty

    @property
    def id(self):
        return self._id

    @property
    def text(self):
        return self._text

    @property
    def difficulty(self):
        return self._difficulty

    @property
    def correct(self):
        return  self._correct

    def choices(self):
        return [ ("a",self._a),("b",self._b),("c",self._c)]

    def to_line(self) -> str:
        return f"{self._id};{self._text};{self._a};{self._b};{self._c};{self._correct};{self._difficulty}"


    @staticmethod
    def from_line(line : str):
       parts=[]
       for p in line.strip().split(";"):
           parts.append(p.strip())
       if len(parts) != 7:
           raise ValueError("Invalid line format!")
       qid=int(parts[0])
       text=parts[1]
       a,b,c=parts[2],parts[3],parts[4]
       correct=parts[5].lower()
       difficulty=parts[6].lower()

       return Question(qid,text,a,b,c,correct,difficulty)


