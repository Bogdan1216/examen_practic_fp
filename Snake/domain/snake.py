class Snake:

    def __init__(self, start_pos):
        self._body = [
            start_pos,
            (start_pos[0], start_pos[1] - 1),
            (start_pos[0], start_pos[1] - 2)
        ]
        self._direction = "right"

    def get_body(self):
        return self._body[:]

    def get_head(self):
        return self._body[0]

    def get_direction(self):
        return self._direction

    def set_direction(self, new_dir):
        self._direction = new_dir

    def move(self, grow):
        """
        Move snake one step.
        If grow is False → tail is removed.
        """
        head = self.get_head()
        if self._direction == "up":
            new_head = (head[0] - 1, head[1])
        elif self._direction == "down":
            new_head = (head[0] + 1, head[1])
        elif self._direction == "left":
            new_head = (head[0], head[1] - 1)
        else:  # right
            new_head = (head[0], head[1] + 1)

        self._body.insert(0, new_head)

        if not grow:
            self._body.pop()
