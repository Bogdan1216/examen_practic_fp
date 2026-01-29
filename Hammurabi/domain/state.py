class GameState:
    """
    Holds the current game state
    """

    def __init__(self, year, population, acres, grain, land_price):
        self._year = year
        self._population = population
        self._acres = acres
        self._grain = grain
        self._land_price = land_price

        # last year stats (for printing)
        self._starved = 0
        self._immigrants = 0
        self._harvest_yield = 0
        self._rats_eaten = 0

    # getters
    def year(self):
        return self._year

    def population(self):
        return self._population

    def acres(self):
        return self._acres

    def grain(self):
        return self._grain

    def land_price(self):
        return self._land_price

    def starved(self):
        return self._starved

    def immigrants(self):
        return self._immigrants

    def harvest_yield(self):
        return self._harvest_yield

    def rats_eaten(self):
        return self._rats_eaten

    # setters (simple)
    def set_year(self, value):
        self._year = value

    def set_population(self, value):
        self._population = value

    def set_acres(self, value):
        self._acres = value

    def set_grain(self, value):
        self._grain = value

    def set_land_price(self, value):
        self._land_price = value

    def set_last_stats(self, starved, immigrants, harvest_yield, rats_eaten):
        self._starved = starved
        self._immigrants = immigrants
        self._harvest_yield = harvest_yield
        self._rats_eaten = rats_eaten
