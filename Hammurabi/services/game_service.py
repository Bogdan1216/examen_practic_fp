import random
from Hammurabi.domain.state import GameState


class GameService:
    """
        land price: random 15..25
        harvest yield: random 1..6 per acre planted
        planting costs 2 grain per acre
        each person needs 20 grain to survive
        immigrants: random 0..10 each year (simple variant)
        rats: 20% chance, eat up to 10% of stored grain (simple variant)
        each person can plant at most 10 acres
        win after year 5 if population > 100 and acres > 1000
    """

    def __init__(self, repo):
        self._repo = repo

    def start_game(self):
        # sample start like in classic problem
        state = GameState(
            year=1,
            population=100,
            acres=1000,
            grain=2800,
            land_price=self._rand_land_price()
        )
        self._repo.set_state(state)

    def get_state(self):
        return self._repo.get_state()



    def _rand_land_price(self):
        return random.randint(15, 25)

    def _rand_harvest_yield(self):
        return random.randint(1, 6)

    def _rand_immigrants(self):
        return random.randint(0, 10)

    def _rats_eat(self, grain):
        # 20% chance
        chance = random.randint(1, 100)
        if chance <= 20:
            # up to 10%
            percent = random.randint(1, 10)
            eaten = (grain * percent) // 100
            return eaten
        return 0



    def compute_starved(self, population, grain_fed):
        """
        Each person needs 20 grain.
        Returns number of starved people.
        """
        fed_people = grain_fed // 20
        if fed_people >= population:
            return 0
        return population - fed_people

    def max_plantable_acres(self, population):
        """
        Each person can plant at most 10 acres.
        """
        return population * 10

    #  main year step

    def play_year(self, acres_buy_sell, grain_feed, acres_plant):
        """
        Apply one year decisions and advance the game state by 1 year.

        Validation rules:
           if acres_buy_sell > 0: need grain >= acres_buy_sell * land_price
           if acres_buy_sell < 0: cannot sell more land than owned
           grain_feed >= 0 and <= grain
           acres_plant >= 0 and <= acres
           acres_plant <= population*10
           planting costs 2 grain per acre => grain must be enough
        """
        s = self._repo.get_state()
        if s is None:
            raise ValueError("Game not started")

        if s.year() > 5:
            raise ValueError("Game already finished")


        if acres_buy_sell > 0:
            cost = acres_buy_sell * s.land_price()
            if cost > s.grain():
                raise ValueError("Not enough grain to buy land")
        else:
            to_sell = -acres_buy_sell
            if to_sell > s.acres():
                raise ValueError("Cannot sell more land than you own")

        if grain_feed < 0:
            raise ValueError("Grain to feed must be >= 0")
        if grain_feed > s.grain():
            raise ValueError("Not enough grain to feed")

        if acres_plant < 0:
            raise ValueError("Acres to plant must be >= 0")
        if acres_plant > s.acres() + acres_buy_sell:
            # note: after buy/sell, land changes
            raise ValueError("Cannot plant more acres than land you have")

        if acres_plant > self.max_plantable_acres(s.population()):
            raise ValueError("Not enough people to plant that much land")

        plant_cost = acres_plant * 2
        # grain available after land transaction + feeding
        grain_after_land = s.grain()
        if acres_buy_sell > 0:
            grain_after_land = grain_after_land - acres_buy_sell * s.land_price()
        else:
            grain_after_land = grain_after_land + (-acres_buy_sell) * s.land_price()

        grain_after_feed = grain_after_land - grain_feed
        if plant_cost > grain_after_feed:
            raise ValueError("Not enough grain to plant (cost is 2 grain per acre)")

        # apply buy/sell
        acres = s.acres() + acres_buy_sell
        grain = grain_after_land

        #  feed
        grain = grain - grain_feed
        starved = self.compute_starved(s.population(), grain_feed)
        new_population = s.population() - starved
        if new_population < 0:
            new_population = 0

        # immigrants (simple)
        immigrants = 0
        if new_population > 0:
            immigrants = self._rand_immigrants()
        new_population = new_population + immigrants

        #  plant & harvest
        grain = grain - plant_cost
        harvest_y = self._rand_harvest_yield()
        harvested = acres_plant * harvest_y
        grain = grain + harvested

        # rats
        rats = self._rats_eat(grain)
        grain = grain - rats

        # next year price
        next_price = self._rand_land_price()

        # update state
        s.set_last_stats(starved, immigrants, harvest_y, rats)
        s.set_population(new_population)
        s.set_acres(acres)
        s.set_grain(grain)
        s.set_land_price(next_price)
        s.set_year(s.year() + 1)

    def is_finished(self):
        s = self._repo.get_state()
        if s is None:
            return False
        return s.year() > 5

    def is_win(self):
        """
        Win condition (simple):
          after 5 years, population > 100 and acres > 1000
        """
        s = self._repo.get_state()
        if s is None:
            return False
        if s.year() <= 5:
            return False
        if s.population() > 100 and s.acres() > 1000:
            return True
        return False
