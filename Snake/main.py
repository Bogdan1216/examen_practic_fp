from Snake.repository.settings_repository import SettingsRepository
from Snake.services.game_service import GameService
from Snake.ui.console import Console

def main():
    settings = SettingsRepository("settings.txt")
    n, apples = settings.load()

    service = GameService(n, apples)
    ui = Console(service)
    ui.run()

main()
