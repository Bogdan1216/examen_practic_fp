from AirTraficControl.repository.flight_repo import FlightRepo
from AirTraficControl.services.flight_service import FlightService
from AirTraficControl.ui.console import Console

def main():
    repo = FlightRepo("flights.txt")
    service = FlightService(repo)
    ui = Console(service)
    ui.run()

main()
