from OrderChaos.services.game_service import GameService

def test_order_wins():
    g = GameService()
    g.make_move(0,0,"X")
    g.make_move(5,0,"O")
    g.make_move(0,1,"X")
    g.make_move(5,1,"O")
    g.make_move(0,2,"X")
    g.make_move(5,2,"O")
    g.make_move(0,3,"X")
    g.make_move(5,3,"O")
    g.make_move(0,4,"X")

    assert g.is_game_over() == True
    assert g.get_winner() == "Order"
