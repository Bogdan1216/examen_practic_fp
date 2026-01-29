import random
from Battleship.domain.board import Board


class GameService:
    """
    Battleship game logic.

    Player has:
      - player_board (ships + shots from computer)
      - targeting_board (shots at computer)
    Computer has:
      - computer_board (ships + shots from player)
    """

    def __init__(self):
        self._player_board = Board(6)
        self._computer_board = Board(6)
        self._targeting_board = Board(6)  # only shots used; ships ignored
        self._started = False

    # getters
    def started(self):
        """Return True if the game started."""
        return self._started

    def player_board(self):
        """Return player's board."""
        return self._player_board

    def computer_board(self):
        """Return computer's board."""
        return self._computer_board

    def targeting_board(self):
        """Return player's targeting board."""
        return self._targeting_board

    # ---------------- placement (func 1 & 2) ----------------

    def place_player_ship(self, cells):
        """
        Place a player's ship (3 cells).
        Rules:
          - exactly 3 distinct cells
          - inside board
          - in a straight line and consecutive (same row or same col)
          - no overlap with existing ships (after replacement rule)
          - if already 2 ships, replace the first added ship (FIFO)
        """
        ship = self._validate_ship_cells(cells, self._player_board)
        self._player_board.add_ship_fifo(ship)

    def _validate_ship_cells(self, cells, board):
        """
        Validate a ship described by 3 (r,c) cells and return normalized list.
        Raises ValueError on invalid ship.
        """
        if len(cells) != 3:
            raise ValueError("Ship must have exactly 3 squares")

        # check inside + distinct
        seen = []
        i = 0
        while i < 3:
            r, c = cells[i]
            if not board.inside(r, c):
                raise ValueError("Ship square outside board")
            # distinct
            j = 0
            while j < len(seen):
                if seen[j] == (r, c):
                    raise ValueError("Ship squares must be distinct")
                j += 1
            seen.append((r, c))
            i += 1

        # check straight line + consecutive
        r0, c0 = cells[0]
        r1, c1 = cells[1]
        r2, c2 = cells[2]

        same_row = (r0 == r1 and r1 == r2)
        same_col = (c0 == c1 and c1 == c2)

        if not same_row and not same_col:
            raise ValueError("Ship must be on same row or same column")

        # normalize order so we can check consecutive
        ship = [(r0, c0), (r1, c1), (r2, c2)]

        if same_row:
            # sort by column (simple sort for 3 items)
            ship = self._sort_by_col(ship)
            if not (ship[1][1] == ship[0][1] + 1 and ship[2][1] == ship[1][1] + 1):
                raise ValueError("Ship squares must be consecutive")
        else:
            ship = self._sort_by_row(ship)
            if not (ship[1][0] == ship[0][0] + 1 and ship[2][0] == ship[1][0] + 1):
                raise ValueError("Ship squares must be consecutive")

        # overlap check against existing ships,
        # BUT if board already has 2 ships, first ship will be removed, so overlap is allowed with that one.
        # simplest approach: simulate what ships remain after replacement
        future_ships = []
        i = 0
        while i < len(board.ships()):
            future_ships.append(board.ships()[i])
            i += 1
        if len(future_ships) == 2:
            future_ships.pop(0)  # the one that will be replaced

        # check overlap with remaining ships
        i = 0
        while i < len(future_ships):
            existing = future_ships[i]
            j = 0
            while j < 3:
                k = 0
                while k < 3:
                    if ship[j] == existing[k]:
                        raise ValueError("Ships cannot overlap")
                    k += 1
                j += 1
            i += 1

        return ship

    def _sort_by_col(self, ship):
        """
        Sort 3 cells by column using simple comparisons.
        """
        a = ship[0]
        b = ship[1]
        c = ship[2]
        # bubble-ish for 3
        if a[1] > b[1]:
            a, b = b, a
        if b[1] > c[1]:
            b, c = c, b
        if a[1] > b[1]:
            a, b = b, a
        return [a, b, c]

    def _sort_by_row(self, ship):
        """
        Sort 3 cells by row using simple comparisons.
        """
        a = ship[0]
        b = ship[1]
        c = ship[2]
        if a[0] > b[0]:
            a, b = b, a
        if b[0] > c[0]:
            b, c = c, b
        if a[0] > b[0]:
            a, b = b, a
        return [a, b, c]

    # ---------------- start game (func 4) ----------------

    def start_game(self):
        """
        Start game only if player placed 2 ships.
        Computer randomly places 2 valid ships.
        """
        if len(self._player_board.ships()) != 2:
            raise ValueError("You must place exactly 2 ships before start")

        self._computer_board = Board(6)
        self._targeting_board = Board(6)
        self._started = True

        self._place_computer_ships()

    def _place_computer_ships(self):
        """
        Randomly place 2 ships for computer using the same rules.
        """
        placed = 0
        while placed < 2:
            ship = self._random_ship()
            try:
                # validate with board rules (no overlap)
                valid = self._validate_ship_cells(ship, self._computer_board)
                self._computer_board.add_ship_fifo(valid)
                placed += 1
            except ValueError:
                # try again
                pass

    def _random_ship(self):
        """
        Generate a random straight consecutive ship of length 3 on 6x6.
        Returns list of 3 (r,c).
        """
        vertical = random.randint(0, 1) == 0
        if vertical:
            r = random.randint(0, 3)  # start row so r+2 fits
            c = random.randint(0, 5)
            return [(r, c), (r + 1, c), (r + 2, c)]
        else:
            r = random.randint(0, 5)
            c = random.randint(0, 3)  # start col so c+2 fits
            return [(r, c), (r, c + 1), (r, c + 2)]

    # ---------------- attack (func 5) ----------------

    def player_attack(self, r, c):
        """
        Player attacks computer at (r,c).
        Updates targeting board (hit/miss) and computer board shots.
        Returns True if hit, False if miss.
        """
        if not self._started:
            raise ValueError("Game not started")

        if not self._computer_board.inside(r, c):
            raise ValueError("Attack outside board")

        if self._targeting_board.was_shot(r, c):
            raise ValueError("You already attacked this square")

        hit = self._computer_board.apply_shot(r, c)
        if hit:
            self._targeting_board.shots()[r][c] = "X"
        else:
            self._targeting_board.shots()[r][c] = "o"
        return hit

    def computer_attack(self):
        """
        Computer attacks a random not-yet-shot square on player's board.
        Returns tuple (r,c,hit).
        """
        if not self._started:
            raise ValueError("Game not started")

        # choose random unshot
        while True:
            r = random.randint(0, 5)
            c = random.randint(0, 5)
            if not self._player_board.was_shot(r, c):
                break

        hit = self._player_board.apply_shot(r, c)
        return (r, c, hit)

    def player_lost(self):
        """Return True if all player ship cells hit."""
        return self._player_board.all_ship_cells_hit()

    def player_won(self):
        """Return True if all computer ship cells hit."""
        return self._computer_board.all_ship_cells_hit()

    # ---------------- cheat (func 6) ----------------

    def get_computer_ships_cells(self):
        """
        Return list of all computer ship cells for cheat display.
        """
        result = []
        i = 0
        ships = self._computer_board.ships()
        while i < len(ships):
            ship = ships[i]
            j = 0
            while j < len(ship):
                result.append(ship[j])
                j += 1
            i += 1
        return result
