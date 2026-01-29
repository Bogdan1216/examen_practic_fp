from Snake.services.game_service import GameService

def test_game_starts():
    game = GameService(7, 3)
    assert game.is_game_over() == False
