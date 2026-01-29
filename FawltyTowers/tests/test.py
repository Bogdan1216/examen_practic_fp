from FawltyTowers.repository.room_repository import RoomRepository
from FawltyTowers.repository.reservation_repository import ReservationRepository
from FawltyTowers.services.hotel_service import HotelService

def test_create_and_delete_reservation():
    # rooms file
    f = open("test_rooms.txt", "w")
    f.write("1,single\n")
    f.write("2,double\n")
    f.write("3,family\n")
    f.close()

    # reservations file
    g = open("test_reservations.txt", "w")
    g.write("1234, 1, Albu, 2, 15.02, 19.02\n")
    g.close()

    room_repo = RoomRepository("test_rooms.txt")
    res_repo = ReservationRepository("test_reservations.txt")
    service = HotelService(room_repo, res_repo)

    r = service.create_reservation("Popescu", "double", 2, "20.02", "22.02")
    assert r is not None
    assert r.get_id() >= 1000 and r.get_id() <= 9999

    service.delete_reservation(r.get_id())
    assert res_repo.find_by_id(r.get_id()) is None
