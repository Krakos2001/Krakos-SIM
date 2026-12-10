from config import Config
from world import World

cfg = Config()
world = World(cfg)

# First loop
for _ in range(100):
    world.step()
    print(world.tick, len(world.creatures))