from Achi.repository.save_repo import SaveRepo
from Achi.services.game_service import GameService
from Achi.ui.console import Console

def main():
    repo = SaveRepo()
    service = GameService(repo)
    ui = Console(service)
    ui.run()

main()
