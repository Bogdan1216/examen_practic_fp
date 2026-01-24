import unittest
from Hangman.controller.controller import Controller, ControllerError


class FakeRepository:
    def __init__(self):
        self._data = []

    def get_all(self):
        return list(self._data)

    def add(self, sentence):
        self._data.append(sentence)


class TestController(unittest.TestCase):

    def setUp(self):
        self.repo = FakeRepository()
        self.ctrl = Controller(self.repo)

    # 1) test pentru add corect
    def test_add_ok(self):
        self.ctrl.add("ana are mere")
        self.assertIn("ana are mere", self.repo.get_all())

    # 2) test pentru add invalid (cuvânt prea scurt)
    def test_add_invalid(self):
        with self.assertRaises(ControllerError):
            self.ctrl.add("aa bbb")

    # 3) test pentru choose_sentence pe listă goală
    def test_choose_empty(self):
        with self.assertRaises(ControllerError):
            self.ctrl.choose_sentence()

    # 4) test pentru choose_sentence normal
    def test_choose_ok(self):
        self.repo.add("sentence one")
        self.repo.add("sentence two")
        result = self.ctrl.choose_sentence()
        self.assertIn(result, self.repo.get_all())


if __name__ == "__main__":
    unittest.main()
