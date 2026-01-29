from GameOfLife.domain.board import Board
from GameOfLife.repository.pattern_repo import PatternRepo
from GameOfLife.repository.state_repo import StateRepo
from GameOfLife.services.game_service import GameService


def test_tick_blinker_one_step():
    patterns = PatternRepo("patterns.txt")
    state = StateRepo()
    s = GameService(patterns, state)
    s.start()

    # place blinker at (2,2) -> middle row has XXX
    s.place("blinker", 2, 2)

    # after 1 tick, it should be vertical in the middle column
    s.tick(1)

    b = s.get_board()

    # expected live cells at (2,3), (3,3), (4,3)
    assert b.is_alive(2, 3)
    assert b.is_alive(3, 3)
    assert b.is_alive(4, 3)

    # and previous horizontal cells should not all be alive
    assert b.is_alive(3, 2) == False
    assert b.is_alive(3, 4) == False
