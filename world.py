from dataclasses import dataclass
import random

class World:
    def __init__(self, cfg):
        self.cfg = cfg
        self.rng = random.Random(cfg.SEED)
        self.tick = 0
        self.creatures = []
        self.food_sources = []

        used = set()
        while len(self.food_sources) < cfg.FOOD_SOURCES:
            x, y = self.random_free_cell(self.food_sources)
            used.add((x, y))
            self.food_sources.append(FoodSource(x, y, cfg.FOOD_PORTIONS))

        for _ in range(cfg.START_CREATURES):
            x = self.rng.randint(0, cfg.GRID_W - 1)
            y = self.rng.randint(0, cfg.GRID_H - 1)
            self.creatures.append(Creature(x, y, 0, cfg.START_ENERGY))

    def step(self):
        self.tick += 1

        for c in self.creatures:
            c.age += 1
            c.energy -= 1
            target = self.closest_food(c)
            if target is not None:
                self.move_toward(c, target)

        self.creatures = [
            c for c in self.creatures
            if c.age < self.cfg.MAX_AGE and c.energy > 0
        ]


    def random_free_cell(self, taken):
        while True:
            x = self.rng.randint(0, self.cfg.GRID_W - 1)
            y = self.rng.randint(0, self.cfg.GRID_H - 1)
            if (x, y) not in taken:
                return x, y

    def closest_food(self, creature):
        best = None
        min_dist = float("inf")
        for source in self.food_sources:
            dist = max(abs(creature.x - source.x), abs(creature.y - source.y))
            if dist < min_dist:
                min_dist = dist
                best = source
        return best

    def move_towards(self, creature, target):
        mov_x = target.x - creature.x
        mov_y = target.y - creature.y
        def sign(x):
            return (x > 0) - (x < 0)
        creature.x += sign(mov_x)
        creature.y += sign(mov_y)


@dataclass
class Creature:
    x: int
    y: int
    age: int
    energy: int 

@dataclass
class FoodSource:
    x: int
    y: int
    portions: int