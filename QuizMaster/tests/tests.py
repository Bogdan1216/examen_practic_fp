import unittest
from QuizMaster.controller.controller import ControllerError,Controller
from QuizMaster.domain.question import Question

class FakeRepo:
    def __init__(self):
        self._data=[]

    def get_all(self):
        return list(self._data)

    def add_question(self, q: Question):
        self._data.append(q)


class Test(unittest.TestCase):
    def setUp(self):
        self._repo=FakeRepo()
        self._controller=Controller(self._repo)

    def test_add_ok(self):
        before=len(self._repo.get_all())
        self._controller.add_from_cmd("add 1;Test?;1;2;3;a;easy")
        after=len(self._repo.get_all())
        self.assertEqual(before+1,after)

    def test_compute_pointS(self):
        self.assertEqual(1,self._controller.compute_points("easy"))
        self.assertEqual(2, self._controller.compute_points("medium"))
        self.assertEqual(3, self._controller.compute_points("hard"))

if __name__=="__main__":
    unittest.main()

