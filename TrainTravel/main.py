from TrainTravel.repository.route_repo import RouteRepo
from TrainTravel.services.route_service import RouteService
from TrainTravel.ui.console import Console

def main():
    repo = RouteRepo("routes.txt")
    service = RouteService(repo)
    ui = Console(service)
    ui.run()

main()
