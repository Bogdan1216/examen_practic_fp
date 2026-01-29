class Console:
    def __init__(self, service):
        self._service = service

    def run(self):
        self._service.start_game()

        print("Hammurabi (5 years)")
        print("Each year you decide:")
        print("  acres to buy/sell (positive=buy, negative=sell)")
        print("  grain to feed")
        print("  acres to plant")
        print("Type 'exit' to quit.\n")

        while True:
            s = self._service.get_state()
            self._print_status(s)

            if self._service.is_finished():
                if self._service.is_win():
                    print("Congratulations! You did a good job.")
                else:
                    print("Game over. You did not do well.")
                return

            cmd = input(">").strip()
            if cmd == "exit":
                return
            if cmd != "":
                print("Use ENTER to continue and answer questions, or 'exit'.")
                continue

            acres_buy_sell = self._read_int("Acres to buy/sell: ")
            grain_feed = self._read_int("Grain to feed: ")
            acres_plant = self._read_int("Acres to plant: ")

            try:
                self._service.play_year(acres_buy_sell, grain_feed, acres_plant)
            except ValueError as e:
                print("Error:", e)
                print("Try again.\n")

    def _read_int(self, prompt):
        while True:
            text = input(prompt).strip()
            try:
                return int(text)
            except ValueError:
                print("Error: please enter an integer")

    def _print_status(self, s):
        y = s.year()
        # For year 1 there is no "previous year" report; still print state.
        print("In year", y, ":")
        print(s.starved(), "people starved.")
        print(s.immigrants(), "people came to the city.")
        print("City population is", s.population())
        print("City owns", s.acres(), "acres of land.")
        print("Harvest was", s.harvest_yield(), "units per acre.")
        print("Rats ate", s.rats_eaten(), "units.")
        print("Land price is", s.land_price(), "units per acre.")
        print("Grain stocks are", s.grain(), "units.\n")
