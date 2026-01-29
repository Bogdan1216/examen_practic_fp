class Console:

    def __init__(self, service):
        self._service = service

    def run(self):
        print("Fawlty Towers - Hotel Reservations")
        print("Commands: add, delete, available, report_month, report_weekday, exit")
        while True:
            cmd = input(">").strip()

            if cmd == "":
                print("Error: empty command")
                continue

            if cmd == "exit":
                print("Bye!")
                return

            if cmd == "add":
                self._ui_add()
            elif cmd == "delete":
                self._ui_delete()
            elif cmd == "available":
                self._ui_available()
            elif cmd == "report_month":
                self._ui_report_month()
            elif cmd == "report_weekday":
                self._ui_report_weekday()
            else:
                print("Error: unknown command")

    def _ui_add(self):
        try:
            name = input("Family name: ").strip()
            room_type = input("Room type (single/double/family): ").strip()
            guests = int(input("Guests (1..4): ").strip())
            arrival = input("Arrival (dd.mm): ").strip()
            departure = input("Departure (dd.mm): ").strip()

            r = self._service.create_reservation(name, room_type, guests, arrival, departure)
            print("Reservation created. ID =", r.get_id(), "Room =", r.get_room_number())
        except ValueError as e:
            print("Error:", e)

    def _ui_delete(self):
        try:
            rid = int(input("Reservation id: ").strip())
            self._service.delete_reservation(rid)
            print("Reservation deleted.")
        except ValueError as e:
            print("Error:", e)

    def _ui_available(self):
        try:
            interval_str = input("Interval (dd.mm-dd.mm): ").strip()
            rooms = self._service.get_available_rooms(interval_str)
            if len(rooms) == 0:
                print("No available rooms.")
            else:
                for r in rooms:
                    print("Room", r.get_number(), "-", r.get_type())
        except ValueError as e:
            print("Error:", e)

    def _ui_report_month(self):
        report = self._service.monthly_report()
        for item in report:
            print("Month", item[0], "->", item[1], "nights")

    def _ui_report_weekday(self):
        report = self._service.weekday_report()
        for item in report:
            print(item[0], "->", item[1], "reserved room-days")
