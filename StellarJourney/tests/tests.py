from StellarJourney.services.game_service import GameService


def test_stars_count():
    service = GameService()
    service.start_game()
    grid = service.get_grid().all()

    count = 0
    r = 0
    while r < 8:
        c = 0
        while c < 8:
            if grid[r][c] == "*":
                count += 1
            c += 1
        r += 1

    assert count == 10
