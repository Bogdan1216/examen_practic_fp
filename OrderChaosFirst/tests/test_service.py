from OrderChaosFirst.services.game_service import GameService


def test_board_initially_empty():
    game = GameService()
    board = game.get_board().all()

    r = 0
    while r < 6:
        c = 0
        while c < 6:
            assert board[r][c] == "."
            c += 1
        r += 1


def test_valid_move():
    game = GameService()
    game.make_move(0, 0, "X")

    board = game.get_board().all()
    assert board[0][0] == "X"


def test_invalid_move_on_occupied_cell():
    game = GameService()
    game.make_move(0, 0, "X")

    error = False
    try:
        game.make_move(0, 0, "O")
    except ValueError:
        error = True

    assert error == True


def test_order_wins_row():
    game = GameService()

    game.make_move(0, 0, "X")  # Order
    game.make_move(5, 0, "O")  # Chaos
    game.make_move(0, 1, "X")
    game.make_move(5, 1, "O")
    game.make_move(0, 2, "X")
    game.make_move(5, 2, "O")
    game.make_move(0, 3, "X")
    game.make_move(5, 3, "O")
    game.make_move(0, 4, "X")  # 5 la rând

    assert game.is_game_over() == True
    assert game.get_winner() == "Order"
