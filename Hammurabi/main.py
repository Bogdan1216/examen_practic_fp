from Hammurabi.repository.state_repo import StateRepo
from Hammurabi.services.game_service import GameService
from Hammurabi.ui.console import Console

def main():
    repo = StateRepo()
    service = GameService(repo)
    ui = Console(service)
    ui.run()

main()
