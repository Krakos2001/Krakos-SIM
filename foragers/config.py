from dataclasses import dataclass

@dataclass
class Config:
    SEED: int = 42
    
    GRID_W: int = 64
    GRID_H: int = 64

    START_CREATURES: int = 10
    MAX_AGE: int = 200
    START_ENERGY: int = 40

    EAT_TIME: int = 3
    FOOD_ENERGY: int = 30
    FOOD_SOURCES: int = 20
    FOOD_PORTIONS: int = 5

    
        