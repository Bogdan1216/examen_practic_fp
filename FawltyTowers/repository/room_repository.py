from FawltyTowers.domain.room import Room

class RoomRepository:

    def __init__(self, filename):
        self._filename = filename
        self._rooms = []
        self._load()

    def _load(self):
        """
        Load rooms from file.
        Raises ValueError if file is empty or invalid.
        """
        f = open(self._filename, "r")
        lines = f.readlines()
        f.close()

        if len(lines) == 0:
            raise ValueError("Rooms file is empty")

        self._rooms = []
        for line in lines:
            line = line.strip()
            if line == "":
                continue
            parts = line.split(",")
            if len(parts) != 2:
                raise ValueError("Invalid room line: " + line)

            number = int(parts[0].strip())
            room_type = parts[1].strip()

            self._rooms.append(Room(number, room_type))

    def get_all(self):
        """
        Return list of Room objects.
        """
        return self._rooms[:]
