class Reservation:

    def __init__(self, res_id, room_number, family_name, guests, arrival, departure):
        self._id = res_id
        self._room = room_number
        self._name = family_name
        self._guests = guests
        self._arrival = arrival
        self._departure = departure

    def get_id(self):
        return self._id

    def get_room_number(self):
        return self._room

    def get_family_name(self):
        return self._name

    def get_guests(self):
        return self._guests

    def get_arrival(self):
        return self._arrival

    def get_departure(self):
        return self._departure
