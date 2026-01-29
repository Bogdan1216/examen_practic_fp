import random
from Snake.domain.snake import Snake
from Snake.domain.board import Board

class GameService:

    def __init__(self, size, apple_count):
        self._board = Board(size)
        mid = size // 2
        self._snake = Snake((mid, mid))
        self._game_over = False

        for _ in range(apple_count):
            self._place_apple()

    def _place_apple(self):
        """
        Place apple randomly, not on snake and not adjacent to another apple.
        """
        while True:
            r = random.randint(0, self._board.get_size() - 1)
            c = random.randint(0, self._board.get_size() - 1)
            pos = (r, c)

            if pos in self._snake.get_body():
                continue

            ok = True
            for a in self._board.get_apples():
                if abs(a[0] - r) + abs(a[1] - c) == 1:
                    ok = False
            if ok:
                self._board.add_apple(pos)
                return

    def change_direction(self, new_dir):
        """
        Change snake direction.
        180-degree turns raise VAlue eror
        """
        current = self._snake.get_direction()
        if (current == "up" and new_dir == "down") or \
           (current == "down" and new_dir == "up") or \
           (current == "left" and new_dir == "right") or \
           (current == "right" and new_dir == "left"):
            raise ValueError("Invalid direction change")

        if new_dir != current:
            self._snake.set_direction(new_dir)

    def move(self, steps):
        """
        Move snake n steps.
        """
        for _ in range(steps):
            if self._game_over:
                return

            next_head = self._next_head()

            if not self._board.inside(next_head):
                self._game_over = True
                return

            if next_head in self._snake.get_body():
                self._game_over = True
                return

            if next_head in self._board.get_apples():
                self._board.remove_apple(next_head)
                self._snake.move(grow=True)
                self._place_apple()
            else:
                self._snake.move(grow=False)

    def _next_head(self):
        head = self._snake.get_head()
        d = self._snake.get_direction()

        if d == "up":
            return (head[0] - 1, head[1])
        if d == "down":
            return (head[0] + 1, head[1])
        if d == "left":
            return (head[0], head[1] - 1)
        return (head[0], head[1] + 1)

    def is_game_over(self):
        return self._game_over

    def get_board(self):
        return self._board

    def get_snake(self):
        return self._snake
