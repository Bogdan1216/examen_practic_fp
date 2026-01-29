from AirTraficControl.domain.flight import Flight
from AirTraficControl.domain.time_utils import time_to_minutes, minutes_to_time


class FlightService:
    """
    Controller/Service layer:
      - validates rules
      - computes reports
    """

    def __init__(self, repo):
        self._repo = repo

    def add_flight(self, fid, dep_city, dep_time_str, arr_city, arr_time_str):
        """
        Functionality 2: Add new flight.
        Validations:
          - id unique
          - duration 15..90
          - times in same day, dep < arr
          - airport cannot handle more than one operation in same minute
        """
        if fid.strip() == "":
            raise ValueError("Empty identifier")
        if dep_city.strip() == "" or arr_city.strip() == "":
            raise ValueError("Empty city")

        if self._repo.find_by_id(fid) is not None:
            raise ValueError("Identifier already exists")

        dep_m = time_to_minutes(dep_time_str)
        arr_m = time_to_minutes(arr_time_str)

        if arr_m <= dep_m:
            raise ValueError("Arrival must be after departure")

        dur = arr_m - dep_m
        if dur < 15 or dur > 90:
            raise ValueError("Flight duration must be between 15 and 90 minutes")

        # airport operation constraint:
        # for each existing flight:
        #  - no other dep/arr can happen at same city and same minute
        flights = self._repo.all()
        i = 0
        while i < len(flights):
            f = flights[i]

            # same minute at same city => not allowed (dep or arr)
            if (f.dep_city() == dep_city and f.dep_time() == dep_m) or (f.arr_city() == dep_city and f.arr_time() == dep_m):
                raise ValueError("Departure airport is busy at that minute")

            if (f.dep_city() == arr_city and f.dep_time() == arr_m) or (f.arr_city() == arr_city and f.arr_time() == arr_m):
                raise ValueError("Arrival airport is busy at that minute")

            i += 1

        self._repo.add(Flight(fid, dep_city, dep_m, arr_city, arr_m))

    def delete_flight(self, fid):
        """
        Functionality 3: delete flight by id.
        """
        self._repo.delete_by_id(fid)

    def airports_by_activity(self):
        """
        Functionality 4:
        Return list of (airport, count) sorted decreasing by count.
        count = departures + arrivals.
        """
        flights = self._repo.all()

        airports = []   # list of airport names
        counts = []     # parallel list of counts

        i = 0
        while i < len(flights):
            f = flights[i]
            self._inc_airport(airports, counts, f.dep_city())
            self._inc_airport(airports, counts, f.arr_city())
            i += 1

        # sort by count desc (simple selection sort)
        n = len(airports)
        i = 0
        while i < n:
            best = i
            j = i + 1
            while j < n:
                if counts[j] > counts[best]:
                    best = j
                j += 1
            if best != i:
                airports[i], airports[best] = airports[best], airports[i]
                counts[i], counts[best] = counts[best], counts[i]
            i += 1

        result = []
        i = 0
        while i < n:
            result.append((airports[i], counts[i]))
            i += 1
        return result

    def _inc_airport(self, airports, counts, name):
        """
        Increase activity count for an airport (helper).
        """
        i = 0
        while i < len(airports):
            if airports[i] == name:
                counts[i] += 1
                return
            i += 1
        airports.append(name)
        counts.append(1)

    def free_time_intervals(self):
        """
        Functionality 5:
        Return list of free intervals (start_minute, end_minute) where no flight is in the air,
        sorted decreasing by length.

        We consider a flight "taking place" in [dep, arr) (airborne minutes).
        Day is [0, 1440).
        """
        flights = self._repo.all()
        intervals = []

        i = 0
        while i < len(flights):
            f = flights[i]
            intervals.append((f.dep_time(), f.arr_time()))
            i += 1

        merged = self._merge_intervals(intervals)

        # compute gaps
        gaps = []
        current = 0
        i = 0
        while i < len(merged):
            a, b = merged[i]
            if a > current:
                gaps.append((current, a))
            if b > current:
                current = b
            i += 1

        if current < 1440:
            gaps.append((current, 1440))

        # sort gaps by length desc
        self._sort_intervals_by_length_desc(gaps)
        return gaps

    def _merge_intervals(self, intervals):
        """
        Merge overlapping intervals.
        intervals: list of (start,end)
        returns merged sorted by start.
        """
        if len(intervals) == 0:
            return []

        # sort by start (selection sort)
        i = 0
        while i < len(intervals):
            best = i
            j = i + 1
            while j < len(intervals):
                if intervals[j][0] < intervals[best][0]:
                    best = j
                j += 1
            if best != i:
                intervals[i], intervals[best] = intervals[best], intervals[i]
            i += 1

        merged = []
        cur_s = intervals[0][0]
        cur_e = intervals[0][1]

        i = 1
        while i < len(intervals):
            s, e = intervals[i]
            if s <= cur_e:
                if e > cur_e:
                    cur_e = e
            else:
                merged.append((cur_s, cur_e))
                cur_s = s
                cur_e = e
            i += 1
        merged.append((cur_s, cur_e))
        return merged

    def _sort_intervals_by_length_desc(self, intervals):
        """
        Sort intervals decreasing by (end-start).
        """
        n = len(intervals)
        i = 0
        while i < n:
            best = i
            j = i + 1
            while j < n:
                len_j = intervals[j][1] - intervals[j][0]
                len_b = intervals[best][1] - intervals[best][0]
                if len_j > len_b:
                    best = j
                j += 1
            if best != i:
                intervals[i], intervals[best] = intervals[best], intervals[i]
            i += 1

    def max_flights_backup_radar(self):
        """
        Functionality 6:
        Backup radar can track only ONE flight at a time.
        Max number of flights that can proceed => maximum set of non-overlapping flights.

        Classic greedy: sort by arrival time, pick earliest finishing compatible flights.

        Returns list of selected flights in chosen order.
        """
        flights = self._repo.all()

        # sort flights by arrival time
        i = 0
        while i < len(flights):
            best = i
            j = i + 1
            while j < len(flights):
                if flights[j].arr_time() < flights[best].arr_time():
                    best = j
                j += 1
            if best != i:
                flights[i], flights[best] = flights[best], flights[i]
            i += 1

        selected = []
        last_end = -1

        i = 0
        while i < len(flights):
            f = flights[i]
            if f.dep_time() >= last_end:
                selected.append(f)
                last_end = f.arr_time()
            i += 1

        return selected

    def format_flight_line(self, f):
        """
        Return flight in required print format:
        05:45 | 06:40 | RO650 | Cluj - Bucuresti
        """
        return minutes_to_time(f.dep_time()) + " | " + minutes_to_time(f.arr_time()) + " | " + f.id() + " | " + f.dep_city() + " - " + f.arr_city()
