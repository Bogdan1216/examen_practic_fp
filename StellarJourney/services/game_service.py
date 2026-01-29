import random
from StellarJourney.domain.grid import Grid


class GameService:

    def __init__(self):
        self._grid = None
        self._player = None     # (r,c)
        self._enemies = []      # list of (r,c)
        self._cheat = False
        self._game_over = False
        self._win = False

    #getters

    def get_grid(self):
        return self._grid

    def get_player(self):
        return self._player

    def is_cheat(self):
        return self._cheat

    def is_game_over(self):
        return self._game_over

    def is_win(self):
        return self._win

    # start

    def start_game(self):
        self._grid = Grid()
        self._player = None
        self._enemies = []
        self._cheat = False
        self._game_over = False
        self._win = False

        self.place_stars(10)
        self._place_player()
        self._place_enemies(3)

    # place stars

    def place_stars(self, count):
        """
        Place exactly `count` stars '*'.
        Rules:
          - no overlap
          - no adjacency (8-neighbours)
        """
        placed = 0
        tries = 0
        while placed < count:
            tries += 1
            if tries > 10000:
                raise ValueError("Could not place stars")

            r = random.randint(0, 7)
            c = random.randint(0, 7)

            if not self._grid.is_empty(r, c):
                continue

            if self._has_adjacent_star(r, c):
                continue

            self._grid.set(r, c, "*")
            placed += 1

    def _has_adjacent_star(self, r, c):
        dr = -1
        while dr <= 1:
            dc = -1
            while dc <= 1:
                if dr == 0 and dc == 0:
                    dc += 1
                    continue

                nr = r + dr
                nc = c + dc
                if self._grid.inside(nr, nc):
                    if self._grid.get(nr, nc) == "*":
                        return True

                dc += 1
            dr += 1
        return False

    #  place player enemies

    def _place_player(self):
        while True:
            r = random.randint(0, 7)
            c = random.randint(0, 7)
            if self._grid.is_empty(r, c):
                self._grid.set(r, c, "E")
                self._player = (r, c)
                return

    def _place_enemies(self, count):
        placed = 0
        while placed < count:
            r = random.randint(0, 7)
            c = random.randint(0, 7)
            if self._grid.is_empty(r, c):
                self._grid.set(r, c, "B")
                self._enemies.append((r, c))
                placed += 1



    def cheat(self):
        self._cheat = True

    def _enemy_is_visible(self, er, ec):
        if self._cheat:
            return True
        pr, pc = self._player
        if abs(pr - er) <= 1 and abs(pc - ec) <= 1:
            if not (pr == er and pc == ec):
                return True
        return False

    def get_visible_view(self):
        """
        Returns a 8x8 matrix of what the player is allowed to see:
        - stars always visible
        - player always visible
        - enemies visible only if adjacent or cheat is ON
        """
        src = self._grid.all()
        view = []
        r = 0
        while r < 8:
            row = []
            c = 0
            while c < 8:
                cell = src[r][c]
                if cell == "B":
                    if self._enemy_is_visible(r, c):
                        row.append("B")
                    else:
                        row.append(".")
                else:
                    row.append(cell)
                c += 1
            view.append(row)
            r += 1
        return view

    #commands

    def warp(self, dest_r, dest_c):
        """

        """
        if self._game_over:
            raise ValueError("Game is finished")

        if not self._grid.inside(dest_r, dest_c):
            raise ValueError("Destination outside board")

        sr, sc = self._player

        if not (sr == dest_r or sc == dest_c or abs(sr - dest_r) == abs(sc - dest_c)):
            raise ValueError("Destination must be on same row/column/diagonal")

        # direction step
        step_r = 0
        step_c = 0
        if dest_r > sr:
            step_r = 1
        elif dest_r < sr:
            step_r = -1

        if dest_c > sc:
            step_c = 1
        elif dest_c < sc:
            step_c = -1

        # check path for stars
        r = sr + step_r
        c = sc + step_c
        while not (r == dest_r and c == dest_c):
            if self._grid.get(r, c) == "*":
                raise ValueError("A star is in the way")
            r += step_r
            c += step_c

        # destination cannot be star
        if self._grid.get(dest_r, dest_c) == "*":
            raise ValueError("Cannot warp onto a star")

        # if enemy -> lose
        if self._grid.get(dest_r, dest_c) == "B":
            self._grid.set(sr, sc, ".")
            self._player = (dest_r, dest_c)
            self._game_over = True
            self._win = False
            return

        # move
        self._grid.set(sr, sc, ".")
        self._grid.set(dest_r, dest_c, "E")
        self._player = (dest_r, dest_c)

    def fire(self, r, c):
        """
        Fire at (r,c).
        Rules (simplified, no reposition):
           target must be adjacent to E
           target must contain enemy B
           destroys that enemy
           if all enemies destroyed -> win
        """
        if self._game_over:
            raise ValueError("Game is finished")

        if not self._grid.inside(r, c):
            raise ValueError("Target outside board")

        pr, pc = self._player
        if abs(pr - r) > 1 or abs(pc - c) > 1:
            raise ValueError("Target not adjacent")

        if self._grid.get(r, c) != "B":
            raise ValueError("No enemy at target")

        # destroy enemy
        self._grid.set(r, c, ".")
        self._remove_enemy(r, c)

        # win check
        if len(self._enemies) == 0:
            self._game_over = True
            self._win = True

    def _remove_enemy(self, r, c):
        i = 0
        while i < len(self._enemies):
            if self._enemies[i] == (r, c):
                self._enemies.pop(i)
                return
            i += 1

