from services.game_service import GameService
import random


def test_fire_on_asteroid_is_error():
    s = GameService(random.Random(1))
    # asteroid at (0,0), ship at (0,6)
    s.setup_for_test(asteroids=[(0, 0)], ships=[(0, 6), (6, 0)], fired=[])
    ok = False
    try:
        s.fire(0, 0)
    except ValueError:
        ok = True
    assert ok == True


def test_fire_same_cell_twice_is_error():
    s = GameService(random.Random(1))
    s.setup_for_test(asteroids=[], ships=[(0, 6), (6, 0)], fired=[(0, 1)])
    ok = False
    try:
        s.fire(0, 1)
    except ValueError:
        ok = True
    assert ok == True


def test_fire_hit_ship_reduces_ships_left():
    s = GameService(random.Random(1))
    # put a ship at (0,6)
    s.setup_for_test(asteroids=[], ships=[(0, 6), (6, 0)], fired=[])
    hit = s.fire(0, 6)
    assert hit == True
    assert s.ships_left() == 1


def test_fire_marks_cell_as_blocked():
    s = GameService(random.Random(1))
    s.setup_for_test(asteroids=[], ships=[(0, 6), (6, 0)], fired=[])
    s.fire(2, 2)
    assert s.grid().get(2, 2) == "-"
