from Battleship.services.game_service import GameService
from Battleship.ui.console import Console

def main():
    service = GameService()
    ui = Console(service)
    ui.run()

main()
#computerul trage complet random într-o celulă care nu a mai fost atacată.
