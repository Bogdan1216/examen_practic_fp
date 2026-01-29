from OrderChaosFirst.services.game_service import GameService
from OrderChaosFirst.ui.console import Console

def main():
    service = GameService()
    ui = Console(service)
    ui.run()

main()
