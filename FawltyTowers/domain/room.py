class Room:

    def __init__(self, number, room_type):
        self._number = number
        self._type = room_type

    def get_number(self):
        return self._number

    def get_type(self):
        return self._type
