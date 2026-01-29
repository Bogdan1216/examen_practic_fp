class Route:
    """
    Train route entity.
    Stores:
      number (int)
      dep_city (str), dep_time (minutes)
      arr_city (str), arr_time (minutes)
      available (int)
      sold (int)
    """

    def __init__(self, number, dep_city, dep_time, arr_city, arr_time, available, sold):
        self._number = number
        self._dep_city = dep_city
        self._dep_time = dep_time
        self._arr_city = arr_city
        self._arr_time = arr_time
        self._available = available
        self._sold = sold

    def number(self):
        return self._number

    def dep_city(self):
        return self._dep_city

    def dep_time(self):
        return self._dep_time

    def arr_city(self):
        return self._arr_city

    def arr_time(self):
        return self._arr_time

    def available(self):
        return self._available

    def sold(self):
        return self._sold

    def set_available(self, x):
        self._available = x

    def set_sold(self, x):
        self._sold = x

    def travel_minutes(self):
        """
        Return travel duration in minutes (assume same day, arrival after departure).
        """
        return self._arr_time - self._dep_time
