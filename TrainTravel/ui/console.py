class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        print("Train Travel")
        print("Commands and formats:")
        print(" add <number> <dep_city> <dep_time> <arr_city> <arr_time> <available>")
        print("   e.g. add 2001 Cluj 10:20 Bucuresti 12:05 50")
        print(" sell <number>")
        print("   e.g. sell 2001")
        print(" income")
        print(" report")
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
                elif parts[0] == "sell":
                    self._cmd_sell(parts)
                elif parts[0] == "income":
                    self._cmd_income(parts)
                elif parts[0] == "report":
                    self._cmd_report(parts)
                else:
                    print("Error: unknown command")
            except ValueError as e:
                print("Error:", e)
            except Exception:
                print("Error: invalid input")

    def _cmd_add(self, parts):
        if len(parts) != 7:
            raise ValueError("Use: add <number> <dep_city> <dep_time> <arr_city> <arr_time> <available>")

        self._service.add_route(parts[1], parts[2], parts[3], parts[4], parts[5], parts[6])
        print("Route added.")

    def _cmd_sell(self, parts):
        if len(parts) != 2:
            raise ValueError("Use: sell <number>")

        try:
            number = int(parts[1])
        except ValueError:
            raise ValueError("Route number must be integer")

        price = self._service.compute_ticket_price(number)
        print("Ticket price is:", price)

        ans = input("Accept? (y/n): ").strip().lower()
        if ans == "y":
            self._service.sell_ticket(number, True)
            print("Sold.")
        else:
            self._service.sell_ticket(number, False)
            print("Canceled (no changes).")

    def _cmd_income(self, parts):
        if len(parts) != 1:
            raise ValueError("Use: income")
        print("Total income:", self._service.total_income())

    def _cmd_report(self, parts):
        if len(parts) != 1:
            raise ValueError("Use: report")

        routes = self._service.report_routes_by_sold_desc()
        i = 0
        while i < len(routes):
            r = routes[i]
            print("Route", r.number(), "sold:", r.sold(), "available:", r.available())
            i += 1
