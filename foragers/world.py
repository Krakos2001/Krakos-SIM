from dataclasses import dataclass
import random

class World:
    def __init__(self, cfg):
        self.cfg = cfg
        self.rng = random.Random(cfg.SEED)
        self.tick = 0
        self.creatures = []
        self.food_sources = []

        while len(self.food_sources) < cfg.FOOD_SOURCES:
            taken = {(f.x, f.y) for f in self.food_sources}
            x, y = self.random_free_cell(taken)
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
            if target is None:
                continue

            if (c.x, c.y) != (target.x, target.y):
                self.move_toward(c, target)
                c.eat_timer = 0
            else:
                c.eat_timer += 1
                if c.eat_timer >= self.cfg.EAT_TIME:
                    if target.portions > 0:
                        c.energy = min(c.energy + self.cfg.FOOD_ENERGY, self.cfg.MAX_ENERGY)
                        target.portions -= 1
                    c.eat_timer = 0

        before = len(self.food_sources)
        self.food_sources = [f for f in self.food_sources if f.portions > 0]
        for _ in range(before - len(self.food_sources)):
            taken = {(f.x, f.y) for f in self.food_sources}
            x, y = self.random_free_cell(taken)
            self.food_sources.append(FoodSource(x, y, self.cfg.FOOD_PORTIONS))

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

    def move_toward(self, creature, target):
        dx = target.x - creature.x
        dy = target.y - creature.y
        def sign(x):
            return (x > 0) - (x < 0)
        creature.x += sign(dx)
        creature.y += sign(dy)


@dataclass
class Creature:
    x: int
    y: int
    age: int
    energy: int 
    eat_timer: int = 0

@dataclass
class FoodSource:
    x: int
    y: int
    portions: int