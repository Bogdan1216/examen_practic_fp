from Achi.repository.save_repo import SaveRepo
from Achi.services.game_service import GameService
from Achi.domain.board import Board


def test_win_detection_row():
    b = Board()
    b.set(1, 0, "X")
    b.set(1, 1, "X")
    b.set(1, 2, "X")
    assert b.is_win("X") == True


def test_computer_instant_win_move():
    repo = SaveRepo()
    s = GameService(repo)
    s.new_game()

    # force movement phase quickly by building a state manually (simple):
    st = s.state()
    st.set_phase("movement")
    st.set_turn("O")

    b = st.board()
    # O can win by moving one piece to complete diagonal
    # Setup:
    # O at (0,0), O at (1,1), empty at (2,2)
    # Put an O somewhere that can move into (2,2) adjacent: (2,1) -> (2,2)
    b.set(0, 0, "O")
    b.set(1, 1, "O")
    b.set(2, 1, "O")
    # also add 1 more O to make 4 pieces total (not mandatory for logic)
    b.set(0, 2, "O")

    # ensure destination empty
    b.set(2, 2, ".")

    s.computer_move()
    assert b.is_win("O") == True
