import random
from FawltyTowers.domain.reservation import Reservation

class ReservationRepository:
    """
    Loads/saves reservations from a text file.
    File format (one reservation per line):
    id, room_number, family_name, guests, arrival, departure
    Example:
    1223, 1, Albu, 2, 15.02, 19.02
    """

    def __init__(self, filename):
        self._filename = filename
        self._data = []
        self._load()

    def _load(self):
        """
        Load reservations from file if file exists and has lines.
        If file is missing, this will raise FileNotFoundError (ok).
        """
        f = open(self._filename, "r")
        lines = f.readlines()
        f.close()

        self._data = []
        for line in lines:
            line = line.strip()
            if line == "":
                continue

            parts = line.split(",")
            if len(parts) != 6:
                raise ValueError("Invalid reservation line: " + line)

            res_id = int(parts[0].strip())
            room_number = int(parts[1].strip())
            family_name = parts[2].strip()
            guests = int(parts[3].strip())
            arrival = parts[4].strip()
            departure = parts[5].strip()

            self._data.append(Reservation(res_id, room_number, family_name, guests, arrival, departure))

    def save_to_file(self):
        """
        Save all reservations to file (overwrite).
        """
        f = open(self._filename, "w")
        for r in self._data:
            line = str(r.get_id()) + ", " + str(r.get_room_number()) + ", " + r.get_family_name() + ", " \
                   + str(r.get_guests()) + ", " + r.get_arrival() + ", " + r.get_departure() + "\n"
            f.write(line)
        f.close()

    def get_all(self):
        """
        Return list of Reservation objects.
        """
        return self._data[:]

    def find_by_id(self, res_id):
        """
        Find reservation by id.
        :param res_id: int
        :return: Reservation or None
        """
        for r in self._data:
            if r.get_id() == res_id:
                return r
        return None

    def add(self, reservation):
        """
        Add reservation if id is unique.
        :param reservation: Reservation
        :raises ValueError: if duplicate id
        """
        if self.find_by_id(reservation.get_id()) is not None:
            raise ValueError("Duplicate reservation id")
        self._data.append(reservation)

    def delete_by_id(self, res_id):
        """
        Delete reservation by id.
        :param res_id: int
        :raises ValueError: if reservation not found
        """
        pos = -1
        i = 0
        while i < len(self._data):
            if self._data[i].get_id() == res_id:
                pos = i
                break
            i += 1

        if pos == -1:
            raise ValueError("Reservation not found")

        self._data.pop(pos)

    def generate_unique_id(self):
        """
        Generate a unique random 4-digit id (1000..9999).
        :return: int
        """
        while True:
            x = random.randint(1000, 9999)
            if self.find_by_id(x) is None:
                return x
