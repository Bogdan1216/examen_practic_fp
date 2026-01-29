import os
from AirTraficControl.repository.flight_repo import FlightRepo
from AirTraficControl.services.flight_service import FlightService


def _make_empty_file(name):
    f = open(name, "w", encoding="utf-8")
    f.close()


def test_add_flight_ok():
    filename = "test_flights.txt"
    _make_empty_file(filename)

    repo = FlightRepo(filename)
    srv = FlightService(repo)

    srv.add_flight("RO1", "Cluj", "05:00", "Iasi", "06:00")
    all_f = repo.all()

    assert len(all_f) == 1
    assert all_f[0].id() == "RO1"

    os.remove(filename)


def test_add_duplicate_id():
    filename = "test_flights.txt"
    _make_empty_file(filename)

    repo = FlightRepo(filename)
    srv = FlightService(repo)

    srv.add_flight("RO1", "Cluj", "05:00", "Iasi", "06:00")

    ok = False
    try:
        srv.add_flight("RO1", "Cluj", "07:00", "Iasi", "08:00")
    except ValueError:
        ok = True

    assert ok == True
    os.remove(filename)


def test_add_invalid_duration():
    filename = "test_flights.txt"
    _make_empty_file(filename)

    repo = FlightRepo(filename)
    srv = FlightService(repo)

    ok = False
    try:
        srv.add_flight("RO1", "Cluj", "05:00", "Iasi", "05:10")  # 10 min < 15
    except ValueError:
        ok = True

    assert ok == True
    os.remove(filename)


def test_add_airport_busy_same_minute():
    filename = "test_flights.txt"
    _make_empty_file(filename)

    repo = FlightRepo(filename)
    srv = FlightService(repo)

    srv.add_flight("RO1", "Cluj", "05:00", "Iasi", "06:00")

    ok = False
    try:
        # same dep city+minute => busy
        srv.add_flight("RO2", "Cluj", "05:00", "Bucuresti", "06:00")
    except ValueError:
        ok = True

    assert ok == True
    os.remove(filename)
