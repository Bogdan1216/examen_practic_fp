from Scramble.services.game_service import GameService
from Scramble.repository.sentence_repository import SentenceRepository

def test_scramble_keeps_length():
    repo = SentenceRepository("sentences.txt")
    service = GameService(repo)

    sentence = "dream without fear"
    scrambled = service._scramble_sentence(sentence)

    assert len(sentence) == len(scrambled)
