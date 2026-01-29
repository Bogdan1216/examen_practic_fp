from FawltyTowers.repository.room_repository import RoomRepository
from FawltyTowers.repository.reservation_repository import ReservationRepository
from FawltyTowers.services.hotel_service import HotelService
from FawltyTowers.ui.console import Console

def main():
    room_repo = RoomRepository("rooms.txt")
    res_repo = ReservationRepository("reservations.txt")
    service = HotelService(room_repo, res_repo)
    ui = Console(service)
    ui.run()

main()
