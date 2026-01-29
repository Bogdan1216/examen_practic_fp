class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        print("Air Traffic Control (00:00 - 23:59)")
        print("Commands and formats:")
        print(" add <id> <dep_city> <dep_time> <arr_city> <arr_time>   e.g. add RO650 Cluj 05:45 Bucuresti 06:40")
        print(" delete <id>                                           e.g. delete RO650")
        print(" airports                                               (activity sorted)")
        print(" free                                                   (free time intervals sorted by length)")
        print(" backup                                                 (max flights with backup radar)")
        print(" exit")
        print()

        while True:
            cmd = input(">").strip()
            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                return

            parts = cmd.split()
            try:
                if parts[0] == "add":
                    self._cmd_add(parts)
                elif parts[0] == "delete":
                    self._cmd_delete(parts)
                elif parts[0] == "airports":
                    self._cmd_airports(parts)
                elif parts[0] == "free":
                    self._cmd_free(parts)
                elif parts[0] == "backup":
                    self._cmd_backup(parts)
                else:
                    print("Error: unknown command")
            except ValueError as e:
                print("Error:", e)

    def _cmd_add(self, parts):
        """
        add <id> <dep_city> <dep_time> <arr_city> <arr_time>
        """
        if len(parts) != 6:
            raise ValueError("Use: add <id> <dep_city> <dep_time> <arr_city> <arr_time>")

        fid = parts[1]
        dep_city = parts[2]
        dep_time = parts[3]
        arr_city = parts[4]
        arr_time = parts[5]

        self._service.add_flight(fid, dep_city, dep_time, arr_city, arr_time)
        print("Flight added.")

    def _cmd_delete(self, parts):
        """
        delete <id>
        """
        if len(parts) != 2:
            raise ValueError("Use: delete <id>")
        self._service.delete_flight(parts[1])
        print("Flight deleted.")

    def _cmd_airports(self, parts):
        """
        airports
        """
        if len(parts) != 1:
            raise ValueError("Use: airports")
        items = self._service.airports_by_activity()
        i = 0
        while i < len(items):
            name, cnt = items[i]
            print(name, ":", cnt)
            i += 1

    def _cmd_free(self, parts):
        """
        free
        """
        if len(parts) != 1:
            raise ValueError("Use: free")
        intervals = self._service.free_time_intervals()
        i = 0
        while i < len(intervals):
            a, b = intervals[i]
            length = b - a
            print("Free:", self._m_to_t(a), "-", self._m_to_t(b), "(length", length, "min)")
            i += 1

    def _cmd_backup(self, parts):
        """
        backup
        """
        if len(parts) != 1:
            raise ValueError("Use: backup")
        flights = self._service.max_flights_backup_radar()
        i = 0
        while i < len(flights):
            print(self._service.format_flight_line(flights[i]))
            i += 1
        print("Total:", len(flights))

    def _m_to_t(self, m):
        """
        Convert minutes to HH:MM (simple helper).
        """
        hh = m // 60
        mm = m % 60
        hh_s = str(hh)
        if hh < 10:
            hh_s = "0" + hh_s
        mm_s = str(mm)
        if mm < 10:
            mm_s = "0" + mm_s
        return hh_s + ":" + mm_s
