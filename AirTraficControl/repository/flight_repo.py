from AirTraficControl.domain.flight import Flight
from AirTraficControl.domain.time_utils import time_to_minutes, minutes_to_time


class FlightRepo:
    """
    File-based repository.
    Loads at start, saves after each modification.
    """

    def __init__(self, filename):
        self._filename = filename
        self._flights = []
        self._load()

    def _load(self):
        """
        Load flights from file. If file missing or corrupted, keep empty list.
        """
        self._flights = []
        try:
            f = open(self._filename, "r", encoding="utf-8")
        except OSError:
            return

        lines = f.readlines()
        f.close()

        i = 0
        while i < len(lines):
            line = lines[i].strip()
            i += 1
            if line == "":
                continue

            parts = line.split(",")
            if len(parts) != 5:
                # corrupted line -> ignore
                continue

            fid = parts[0].strip()
            dep_city = parts[1].strip()
            dep_t = parts[2].strip()
            arr_city = parts[3].strip()
            arr_t = parts[4].strip()

            try:
                dep_m = time_to_minutes(dep_t)
                arr_m = time_to_minutes(arr_t)
            except ValueError:
                continue

            self._flights.append(Flight(fid, dep_city, dep_m, arr_city, arr_m))

    def _save(self):
        """
        Save flights to file in the required format.
        """
        f = open(self._filename, "w", encoding="utf-8")
        i = 0
        while i < len(self._flights):
            fl = self._flights[i]
            line = fl.id() + "," + fl.dep_city() + "," + minutes_to_time(fl.dep_time()) + "," + fl.arr_city() + "," + minutes_to_time(fl.arr_time())
            f.write(line + "\n")
            i += 1
        f.close()

    def all(self):
        """
        Return a copy list of flights (simple shallow copy).
        """
        result = []
        i = 0
        while i < len(self._flights):
            result.append(self._flights[i])
            i += 1
        return result

    def find_by_id(self, fid):
        """
        Return Flight if found, else None.
        """
        i = 0
        while i < len(self._flights):
            if self._flights[i].id() == fid:
                return self._flights[i]
            i += 1
        return None

    def add(self, flight):
        """
        Add flight and save.
        """
        self._flights.append(flight)
        self._save()

    def delete_by_id(self, fid):
        """
        Delete flight by id and save.
        Raises ValueError if not found.
        """
        i = 0
        while i < len(self._flights):
            if self._flights[i].id() == fid:
                self._flights.pop(i)
                self._save()
                return
            i += 1
        raise ValueError("Flight not found")
