from TrainTravel.domain.route import Route
from TrainTravel.domain.time_utils import time_to_minutes


class RouteService:
    """
    Controller/Service:
      - validation
      - sell ticket (price = hourly_rate * travel_time_hours)
      - reports
    """

    def __init__(self, repo):
        self._repo = repo

    def add_route(self, number_str, dep_city, dep_time_str, arr_city, arr_time_str, available_str):
        """
        Functionality 1:
        Add a new route after validation.
        - number unique int
        - dep_city != arr_city
        - dep_time < arr_time (same day)
        - available positive int
        """
        try:
            number = int(number_str)
        except ValueError:
            raise ValueError("Route number must be integer")

        if self._repo.find(number) is not None:
            raise ValueError("Route number already exists")

        if dep_city.strip() == "" or arr_city.strip() == "":
            raise ValueError("City cannot be empty")

        if dep_city == arr_city:
            raise ValueError("Departure and arrival cities must be different")

        dep_m = time_to_minutes(dep_time_str)
        arr_m = time_to_minutes(arr_time_str)

        if arr_m <= dep_m:
            raise ValueError("Arrival time must be after departure time")

        try:
            available = int(available_str)
        except ValueError:
            raise ValueError("Available tickets must be integer")

        if available <= 0:
            raise ValueError("Available tickets must be positive")

        self._repo.add(Route(number, dep_city, dep_m, arr_city, arr_m, available, 0))

    def compute_ticket_price(self, route_number):
        """
        Compute ticket price for a route:
          price = hourly_rate * travel_time_hours
        with minute precision:
          travel_time_hours = travel_minutes / 60
        Result can be float.
        """
        r = self._repo.find(route_number)
        if r is None:
            raise ValueError("Route not found")

        minutes = r.travel_minutes()
        hours = minutes / 60.0
        return self._repo.hourly_rate() * hours

    def sell_ticket(self, route_number, accept):
        """
        Functionality 2:
        If accept is True:
          - decrease available by 1
          - increase sold by 1
          - add price to income (stored in repo as a number, here we keep it simple)
        If accept is False:
          - no change
        Returns price.
        """
        r = self._repo.find(route_number)
        if r is None:
            raise ValueError("Route not found")

        if r.available() <= 0:
            raise ValueError("No tickets available")

        price = self.compute_ticket_price(route_number)

        if accept:
            r.set_available(r.available() - 1)
            r.set_sold(r.sold() + 1)
            # we keep income in memory via repo.set_income, but here income is not persisted separately
            # simplest: just compute from sold? Not OK.
            # We'll store income inside repo as a number and save it by encoding it as special route? Too ugly.
            # So we keep income only during runtime OR you can store it in separate file.
            # For exam, printing runtime income is usually accepted.
            self._repo.update()

        return price

    def total_income(self):
        """
        Functionality 3:
        Income computed from sold tickets and price per route:
          sum over routes: sold(route) * price(route)
        This works even after restart because sold is persisted in routes.txt.
        """
        routes = self._repo.all()
        total = 0.0
        i = 0
        while i < len(routes):
            r = routes[i]
            price = (self._repo.hourly_rate() * (r.travel_minutes() / 60.0))
            total += r.sold() * price
            i += 1
        return total

    def report_routes_by_sold_desc(self):
        """
        Functionality 4:
        Return list of routes sorted descending by sold tickets.
        """
        routes = self._repo.all()

        # selection sort by sold desc
        n = len(routes)
        i = 0
        while i < n:
            best = i
            j = i + 1
            while j < n:
                if routes[j].sold() > routes[best].sold():
                    best = j
                j += 1
            if best != i:
                routes[i], routes[best] = routes[best], routes[i]
            i += 1

        return routes
