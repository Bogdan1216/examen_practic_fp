import os
from TrainTravel.repository.route_repo import RouteRepo
from TrainTravel.services.route_service import RouteService


def _write_file(name, text):
    f = open(name, "w", encoding="utf-8")
    f.write(text)
    f.close()


def test_add_route_ok():
    fn = "test_routes.txt"
    _write_file(fn, "10\n100,Cluj,10:00,Iasi,11:00,5,0\n")

    repo = RouteRepo(fn)
    srv = RouteService(repo)

    srv.add_route("200", "SatuMare", "12:00", "Bucuresti", "13:00", "10")
    r = repo.find(200)

    assert r is not None
    assert r.available() == 10
    assert r.sold() == 0

    os.remove(fn)


def test_add_route_duplicate_number():
    fn = "test_routes.txt"
    _write_file(fn, "10\n200,Cluj,10:00,Iasi,11:00,5,0\n")

    repo = RouteRepo(fn)
    srv = RouteService(repo)

    ok = False
    try:
        srv.add_route("200", "Cluj", "12:00", "Bucuresti", "13:00", "10")
    except ValueError:
        ok = True

    assert ok == True
    os.remove(fn)


def test_compute_price_minutes_precision():
    fn = "test_routes.txt"
    # hourly rate = 30; duration 90 min => 1.5h => price 45.0
    _write_file(fn, "30\n1,Cluj,10:00,Iasi,11:30,5,0\n")

    # reload to ensure parsing works
    repo = RouteRepo(fn)
    srv = RouteService(repo)

    price = srv.compute_ticket_price(1)
    assert price == 45.0

    os.remove(fn)


def test_sell_ticket_accept_changes_counts():
    fn = "test_routes.txt"
    _write_file(fn, "10\n1,Cluj,10:00,Iasi,11:00,2,0\n")

    repo = RouteRepo(fn)
    srv = RouteService(repo)

    srv.sell_ticket(1, True)
    r = repo.find(1)

    assert r.available() == 1
    assert r.sold() == 1

    os.remove(fn)


def test_sell_ticket_decline_no_change():
    fn = "test_routes.txt"
    _write_file(fn, "10\n1,Cluj,10:00,Iasi,11:00,2,0\n")

    repo = RouteRepo(fn)
    srv = RouteService(repo)

    srv.sell_ticket(1, False)
    r = repo.find(1)

    assert r.available() == 2
    assert r.sold() == 0

    os.remove(fn)


def test_total_income_uses_sold_persisted():
    fn = "test_routes.txt"
    # hourly rate=20; duration 60 min => price=20
    # sold=3 => income=60
    _write_file(fn, "20\n1,Cluj,10:00,Iasi,11:00,5,3\n")

    repo = RouteRepo(fn)
    srv = RouteService(repo)

    inc = srv.total_income()
    assert inc == 60.0

    os.remove(fn)
