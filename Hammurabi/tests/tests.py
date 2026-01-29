from Hammurabi.repository.state_repo import StateRepo
from Hammurabi.services.game_service import GameService

def test_compute_starved():
    repo = StateRepo()
    s = GameService(repo)

    assert s.compute_starved(100, 2000) == 0     # 2000 feeds 100 people
    assert s.compute_starved(100, 0) == 100      # nobody fed
    assert s.compute_starved(100, 1999) == 1     # feeds 99 people
