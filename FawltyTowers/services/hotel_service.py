from datetime import date
from FawltyTowers.domain.reservation import Reservation

class HotelService:

    def __init__(self, room_repo, res_repo):
        self._room_repo = room_repo
        self._res_repo = res_repo


    def _parse_ddmm(self, s):
        """
        Convert "dd.mm" to datetime.date(2018, mm, dd).
        :param s: string "dd.mm"
        :return: date object
        :raises ValueError: invalid format
        """
        parts = s.split(".")
        if len(parts) != 2:
            raise ValueError("Invalid date format (expected dd.mm)")

        dd = int(parts[0])
        mm = int(parts[1])

        return date(2026, mm, dd)

    def _overlap(self, a1, a2, b1, b2):
        """
        Check if two intervals overlap.
        Interval is [start, end) (end not included).
        :return: True/False
        """
        # overlap exists if start1 < end2 and start2 < end1
        if a1 < b2 and b1 < a2:
            return True
        return False

    def _room_is_available(self, room_number, start, end):
        """
        Check if room is free in interval [start, end).
        """
        all_res = self._res_repo.get_all()
        for r in all_res:
            if r.get_room_number() == room_number:
                r_start = self._parse_ddmm(r.get_arrival())
                r_end = self._parse_ddmm(r.get_departure())
                if self._overlap(start, end, r_start, r_end):
                    return False
        return True

    #functionality 2

    def create_reservation(self, family_name, room_type, guests, arrival, departure):
        """
        Create a reservation:validate input,choose an available room of the required type,
        generate unique 4-digit reservation id,add to repository, save to file
        :return: Reservation created
        :raises ValueError: validation errors OR no room available
        """
        if family_name is None or family_name.strip() == "":
            raise ValueError("Family name required")

        if room_type not in ["single", "double", "family"]:
            raise ValueError("Invalid room type")

        if guests < 1 or guests > 4:
            raise ValueError("Guests must be between 1 and 4")

        start = self._parse_ddmm(arrival)
        end = self._parse_ddmm(departure)

        if end <= start:
            raise ValueError("Departure must be after arrival")

        rooms = self._room_repo.get_all()

        # find first available room of that type
        chosen_room = None
        for room in rooms:
            if room.get_type() == room_type:
                if self._room_is_available(room.get_number(), start, end):
                    chosen_room = room
                    break

        if chosen_room is None:
            raise ValueError("No available rooms of that type")

        res_id = self._res_repo.generate_unique_id()
        reservation = Reservation(res_id, chosen_room.get_number(), family_name.strip(), guests, arrival, departure)

        self._res_repo.add(reservation)
        self._res_repo.save_to_file()

        return reservation

    #functionality 3

    def delete_reservation(self, res_id):
        """
        Delete reservation by id.
        :param res_id: int
        :raises ValueError: if not found
        """
        self._res_repo.delete_by_id(res_id)
        self._res_repo.save_to_file()

    # functionality 4

    def get_available_rooms(self, interval_str):
        """
        Show available rooms for an interval like "dd.mm-dd.mm" or "dd.mm - dd.mm".
        :return: list of Room objects that are available
        """
        s = interval_str.replace(" ", "")
        parts = s.split("-")
        if len(parts) != 2:
            raise ValueError("Invalid interval format. Use dd.mm-dd.mm")

        start = self._parse_ddmm(parts[0])
        end = self._parse_ddmm(parts[1])
        if end <= start:
            raise ValueError("End date must be after start date")

        rooms = self._room_repo.get_all()
        available = []

        for room in rooms:
            if self._room_is_available(room.get_number(), start, end):
                available.append(room)

        return available

    # functionality 5

    def monthly_report(self):
        """
        Return months ordered descending by number of reserved nights.
        Output format: list of tuples (month_number, nights)
        Handles reservations crossing months.
        """
        # months 1..12
        nights_per_month = []
        i = 0
        while i < 13:
            nights_per_month.append(0)
            i += 1

        all_res = self._res_repo.get_all()
        for r in all_res:
            start = self._parse_ddmm(r.get_arrival())
            end = self._parse_ddmm(r.get_departure())

            current = start
            while current < end:
                nights_per_month[current.month] += 1
                # next day
                current = date(2018, current.month, current.day)  # rebuild safe-ish
                current = current.toordinal() + 1
                current = date.fromordinal(current)

        result = []
        m = 1
        while m <= 12:
            result.append((m, nights_per_month[m]))
            m += 1

        # simple sort descending by nights (bubble sort, simple)
        n = len(result)
        i = 0
        while i < n:
            j = 0
            while j < n - 1:
                if result[j][1] < result[j + 1][1]:
                    tmp = result[j]
                    result[j] = result[j + 1]
                    result[j + 1] = tmp
                j += 1
            i += 1

        return result

    # functionality 6

    def weekday_report(self):
        """
        Return weekdays Monday..Sunday ordered descending by reserved room-days.
        Output: list of tuples (weekday_name, count)
        """
        # Monday=0 ... Sunday=6
        counts = [0, 0, 0, 0, 0, 0, 0]

        all_res = self._res_repo.get_all()
        for r in all_res:
            start = self._parse_ddmm(r.get_arrival())
            end = self._parse_ddmm(r.get_departure())

            current = start
            while current < end:
                wd = current.weekday()
                counts[wd] += 1
                current = current.toordinal() + 1
                current = date.fromordinal(current)

        names = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        result = []
        i = 0
        while i < 7:
            result.append((names[i], counts[i]))
            i += 1

        # sort descending by count (simple)
        n = len(result)
        i = 0
        while i < n:
            j = 0
            while j < n - 1:
                if result[j][1] < result[j + 1][1]:
                    tmp = result[j]
                    result[j] = result[j + 1]
                    result[j + 1] = tmp
                j += 1
            i += 1

        return result
