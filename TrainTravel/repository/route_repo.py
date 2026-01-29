from TrainTravel.domain.route import Route
from TrainTravel.domain.time_utils import time_to_minutes, minutes_to_time


class RouteRepo:
    """
    File-based repository.
    First line: hourly_rate (int).
    Each next line: number,depCity,depTime,arrCity,arrTime,available,sold
    Note: the statement's sample doesn't show sold, but we store it as 7th field.
          If missing, sold=0.
    """

    def __init__(self, filename):
        self._filename = filename
        self._hourly_rate = 0
        self._routes = []
        self._income = 0
        self._load()

    def hourly_rate(self):
        """Return flat hourly rate (int)."""
        return self._hourly_rate

    def income(self):
        """Return current income (int)."""
        return self._income

    def set_income(self, x):
        """Set income to x and save."""
        self._income = x
        self._save()

    def _load(self):
        """
        Load from file.
        If file missing/corrupted, start with empty routes and rate 0.
        """
        self._routes = []
        self._income = 0
        try:
            f = open(self._filename, "r", encoding="utf-8")
        except OSError:
            self._hourly_rate = 0
            return

        lines = f.readlines()
        f.close()

        if len(lines) == 0:
            self._hourly_rate = 0
            return

        try:
            self._hourly_rate = int(lines[0].strip())
        except ValueError:
            self._hourly_rate = 0
            return

        i = 1
        while i < len(lines):
            line = lines[i].strip()
            i += 1
            if line == "":
                continue

            parts = line.split(",")
            # allow 6 fields (no sold) OR 7 fields (with sold)
            if not (len(parts) == 6 or len(parts) == 7):
                continue

            try:
                number = int(parts[0].strip())
                dep_city = parts[1].strip()
                dep_m = time_to_minutes(parts[2].strip())
                arr_city = parts[3].strip()
                arr_m = time_to_minutes(parts[4].strip())
                available = int(parts[5].strip())
                sold = 0
                if len(parts) == 7:
                    sold = int(parts[6].strip())
            except Exception:
                continue

            self._routes.append(Route(number, dep_city, dep_m, arr_city, arr_m, available, sold))

    def _save(self):
        """
        Save current data back to file.
        We also store sold count (7th field) so report works.
        """
        f = open(self._filename, "w", encoding="utf-8")
        f.write(str(self._hourly_rate) + "\n")

        i = 0
        while i < len(self._routes):
            r = self._routes[i]
            line = (
                str(r.number()) + "," +
                r.dep_city() + "," +
                minutes_to_time(r.dep_time()) + "," +
                r.arr_city() + "," +
                minutes_to_time(r.arr_time()) + "," +
                str(r.available()) + "," +
                str(r.sold())
            )
            f.write(line + "\n")
            i += 1

        f.close()

    def all(self):
        """Return shallow copy list of routes."""
        result = []
        i = 0
        while i < len(self._routes):
            result.append(self._routes[i])
            i += 1
        return result

    def find(self, number):
        """Return Route by number or None."""
        i = 0
        while i < len(self._routes):
            if self._routes[i].number() == number:
                return self._routes[i]
            i += 1
        return None

    def add(self, route):
        """Add route and save."""
        self._routes.append(route)
        self._save()

    def update(self):
        """Save current routes list to file."""
        self._save()
