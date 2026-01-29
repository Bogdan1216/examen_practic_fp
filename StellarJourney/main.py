from StellarJourney.services.game_service import GameService
from StellarJourney.ui.console import Console

def main():
    service = GameService()
    ui = Console(service)
    ui.run()

main()
