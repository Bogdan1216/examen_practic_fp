from services.game_service import GameService
from ui.console import Console

def main():
    s = GameService()
    ui = Console(s)
    ui.run()

main()
