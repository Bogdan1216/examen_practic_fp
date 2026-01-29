class Flight:
    """
    Flight entity:
      id, dep_city, dep_time(min), arr_city, arr_time(min)
    """

    def __init__(self, fid, dep_city, dep_time, arr_city, arr_time):
        self._id = fid
        self._dep_city = dep_city
        self._dep_time = dep_time
        self._arr_city = arr_city
        self._arr_time = arr_time

    def id(self):
        return self._id

    def dep_city(self):
        return self._dep_city

    def dep_time(self):
        return self._dep_time

    def arr_city(self):
        return self._arr_city

    def arr_time(self):
        return self._arr_time

    def duration(self):
        """
        Return flight duration in minutes.
        """
        return self._arr_time - self._dep_time
