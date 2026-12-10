from foragers.config import Config
from foragers.world import World

cfg = Config()
world = World(cfg)

# First loop
for _ in range(1000):
    world.step()
    print(world.tick, len(world.creatures))
