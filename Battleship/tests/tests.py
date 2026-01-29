from Battleship.services.game_service import GameService


def test_place_two_ships_ok():
    s = GameService()
    s.place_player_ship([(0, 0), (0, 1), (0, 2)])
    s.place_player_ship([(2, 0), (3, 0), (4, 0)])
    assert len(s.player_board().ships()) == 2


def test_overlap_not_allowed():
    s = GameService()
    s.place_player_ship([(0, 0), (0, 1), (0, 2)])

    failed = False
    try:
        s.place_player_ship([(0, 2), (0, 3), (0, 4)])  # overlaps at (0,2)
    except ValueError:
        failed = True

    assert failed == True


def test_replaces_first_ship_fifo():
    s = GameService()

    # first ship
    s.place_player_ship([(0, 0), (0, 1), (0, 2)])
    # second ship
    s.place_player_ship([(2, 0), (2, 1), (2, 2)])

    # third ship -> should replace the FIRST ship
    s.place_player_ship([(4, 0), (4, 1), (4, 2)])

    ships = s.player_board().ships()
    assert len(ships) == 2

    # first one should now be the old second ship
    assert ships[0] == [(2, 0), (2, 1), (2, 2)]
    assert ships[1] == [(4, 0), (4, 1), (4, 2)]
