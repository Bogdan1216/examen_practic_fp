from Scramble.repository.sentence_repository import SentenceRepository
from Scramble.services.game_service import GameService
from Scramble.ui.console import Console

repo = SentenceRepository("sentences.txt")
service = GameService(repo)
ui = Console(service)
ui.run()
