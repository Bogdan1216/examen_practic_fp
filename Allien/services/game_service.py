import random
from domain.grid import Grid


class GameService:
    """
    Game logic for Alien Defence.

    Uses Chebyshev distance:
      dist((r,c), (er,ec)) = max(|r-er|, |c-ec|)
    """

    def __init__(self, rnd=None):
        """
        Create service.
        rnd can be a random.Random instance (useful for tests).
        """
        if rnd is None:
            rnd = random.Random()
        self._rnd = rnd

        self._grid = None
        self._earth = (3, 3)  # center for 7x7
        self._ships = []     # list of (r,c) for alive ships
        self._cheat = False
        self._game_over = False
        self._win = False

    # -------- getters --------

    def grid(self):
        """Return Grid."""
        return self._grid

    def is_cheat(self):
        """Return cheat flag."""
        return self._cheat

    def is_game_over(self):
        """Return True if game finished."""
        return self._game_over

    def is_win(self):
        """Return True if player won."""
        return self._win

    def ships_left(self):
        """Return number of remaining ships."""
        return len(self._ships)

    # -------- start / setup --------

    def start_game(self):
        """
        Start a new random game:
          - create 7x7 grid
          - place Earth at center
          - place 8 asteroids '*' with no adjacency among them
          - place 2 ships 'X' on distance 3 (border) not on asteroids
        """
        self._grid = Grid(7)
        self._ships = []
        self._cheat = False
        self._game_over = False
        self._win = False

        er, ec = self._earth
        self._grid.set(er, ec, "E")

        self._place_asteroids(8)
        self._place_ships(2)

    def setup_for_test(self, asteroids, ships, fired):
        """
        Helper for tests: create a controlled board.
        asteroids: list of (r,c)
        ships: list of (r,c)
        fired: list of (r,c)  -> will be '-'
        """
        self._grid = Grid(7)
        self._ships = []
        self._cheat = False
        self._game_over = False
        self._win = False

        er, ec = self._earth
        self._grid.set(er, ec, "E")

        i = 0
        while i < len(asteroids):
            r, c = asteroids[i]
            self._grid.set(r, c, "*")
            i += 1

        i = 0
        while i < len(fired):
            r, c = fired[i]
            self._grid.set(r, c, "-")
            i += 1

        i = 0
        while i < len(ships):
            r, c = ships[i]
            self._ships.append((r, c))
            self._grid.set(r, c, "X")
            i += 1

    # -------- placing rules --------

    def _has_adjacent_asteroid(self, r, c):
        """
        Return True if an asteroid exists in the 8-neighbourhood of (r,c).
        """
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

    def _place_asteroids(self, count):
        """
        Place `count` asteroids '*':
          - not on Earth
          - no asteroid adjacency (row/col/diag)
        """
        placed = 0
        tries = 0
        while placed < count:
            tries += 1
            if tries > 10000:
                raise ValueError("Could not place asteroids")

            r = self._rnd.randint(0, 6)
            c = self._rnd.randint(0, 6)

            if self._grid.get(r, c) != ".":
                continue

            if self._has_adjacent_asteroid(r, c):
                continue

            self._grid.set(r, c, "*")
            placed += 1

    def _dist(self, r, c):
        """
        Chebyshev distance to Earth.
        """
        er, ec = self._earth
        dr = r - er
        if dr < 0:
            dr = -dr
        dc = c - ec
        if dc < 0:
            dc = -dc
        if dr > dc:
            return dr
        return dc

    def _place_ships(self, count):
        """
        Place ships 'X' at distance 3 from Earth (border squares).
        Must not overlap asteroids, Earth, or each other.
        """
        placed = 0
        tries = 0
        while placed < count:
            tries += 1
            if tries > 10000:
                raise ValueError("Could not place ships")

            r = self._rnd.randint(0, 6)
            c = self._rnd.randint(0, 6)

            if self._dist(r, c) != 3:
                continue

            if self._grid.get(r, c) != ".":
                continue

            self._grid.set(r, c, "X")
            self._ships.append((r, c))
            placed += 1

    # -------- view for UI --------

    def get_view(self):
        """
        Return a 7x7 matrix for display:
          - Earth always visible
          - asteroids visible
          - fired '-' visible
          - ships visible only if cheat is ON
        """
        src = self._grid.all()
        view = []
        r = 0
        while r < 7:
            row = []
            c = 0
            while c < 7:
                cell = src[r][c]
                if cell == "X" and not self._cheat:
                    row.append(".")
                else:
                    row.append(cell)
                c += 1
            view.append(row)
            r += 1
        return view

    def cheat(self):
        """Enable cheat mode (ships become visible)."""
        self._cheat = True

    # -------- main command: fire --------

    def fire(self, r, c):
        """
        Fire at (r,c).

        Rules:
          - if cell is '*' (asteroid) -> error
          - if cell is '-' (already fired) -> error
          - otherwise mark cell as '-'
          - if ship was there, destroy it (remove from list)
          - after firing, move remaining ships
          - if a ship becomes adjacent to Earth -> lose
          - if all ships destroyed -> win
        """
        if self._game_over:
            raise ValueError("Game is finished")

        if not self._grid.inside(r, c):
            raise ValueError("Outside board")

        cell = self._grid.get(r, c)

        if cell == "*":
            raise ValueError("Cannot fire on an asteroid")
        if cell == "-":
            raise ValueError("Already fired there")
        if cell == "E":
            raise ValueError("Cannot fire on Earth")

        hit_ship = False
        if cell == "X":
            hit_ship = True
            self._remove_ship(r, c)

        # mark fired square as blocked
        self._grid.set(r, c, "-")

        # win check (after marking)
        if len(self._ships) == 0:
            self._game_over = True
            self._win = True
            return hit_ship

        # move ships
        self._move_ships()

        # lose check: ship adjacent to Earth
        if self._any_ship_adjacent_to_earth():
            self._game_over = True
            self._win = False

        return hit_ship

    def _remove_ship(self, r, c):
        """
        Remove ship (r,c) from list and clear grid cell (will be set to '-' by fire anyway).
        """
        i = 0
        while i < len(self._ships):
            if self._ships[i] == (r, c):
                self._ships.pop(i)
                return
            i += 1

    def _any_ship_adjacent_to_earth(self):
        """
        Return True if at least one ship is at distance 1 from Earth.
        """
        i = 0
        while i < len(self._ships):
            r, c = self._ships[i]
            if self._dist(r, c) == 1:
                return True
            i += 1
        return False

    def _cell_free_for_ship(self, r, c):
        """
        A ship can move only on '.' cells (empty).
        It cannot move on E, *, -, or another ship.
        """
        return self._grid.get(r, c) == "."

    def _choose_target_cells(self, wanted_dist):
        """
        Return list of empty cells at distance wanted_dist.
        """
        cells = []
        r = 0
        while r < 7:
            c = 0
            while c < 7:
                if self._dist(r, c) == wanted_dist and self._cell_free_for_ship(r, c):
                    cells.append((r, c))
                c += 1
            r += 1
        return cells

    def _move_ships(self):
        """
        After each fire, each remaining ship teleports:
          - 50%: same distance
          - 50%: 1 closer (distance-1)
        If no valid cell exists, the ship stays.
        Ships are moved one by one.
        """
        new_positions = []

        i = 0
        while i < len(self._ships):
            sr, sc = self._ships[i]
            d = self._dist(sr, sc)

            # remove ship from grid temporarily (so it doesn't block itself)
            self._grid.set(sr, sc, ".")

            coin = self._rnd.randint(0, 1)  # 0 or 1
            wanted = d
            if coin == 1 and d > 1:
                wanted = d - 1

            targets = self._choose_target_cells(wanted)

            # fallback: try the other distance if none
            if len(targets) == 0:
                other = d
                if wanted == d:
                    if d > 1:
                        other = d - 1
                else:
                    other = d
                targets = self._choose_target_cells(other)

            # if still none, stay in place (if possible)
            if len(targets) == 0:
                tr, tc = sr, sc
                # if current cell became occupied (rare), just pick any empty
                if not self._cell_free_for_ship(tr, tc):
                    any_cells = self._choose_target_cells(d)
                    if len(any_cells) > 0:
                        tr, tc = any_cells[0]
                new_positions.append((tr, tc))
                self._grid.set(tr, tc, "X")
            else:
                idx = self._rnd.randint(0, len(targets) - 1)
                tr, tc = targets[idx]
                new_positions.append((tr, tc))
                self._grid.set(tr, tc, "X")

            i += 1

        self._ships = new_positions
