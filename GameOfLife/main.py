from GameOfLife.repository.pattern_repo import PatternRepo
from GameOfLife.repository.state_repo import StateRepo
from GameOfLife.services.game_service import GameService
from GameOfLife.ui.console import Console

def main():
    patterns = PatternRepo("patterns.txt")
    state = StateRepo()
    service = GameService(patterns, state)
    ui = Console(service)
    ui.run()

main()
