import numpy as np
from dataclasses import dataclass
from enum import StrEnum, auto

#=============================================================#
#       RUNTIME SETTINGS
#=============================================================#

TICKRATE = 20                       # in t/s
TIMERATE = 10                       # in s/s
DURATION = 60                       # in s
RESOLUTION = 4                      # in voxels/edge
t = TICKRATE

#=============================================================#
#       ENVIRONMENT SETTINGS
#=============================================================#

AMBIENT = 20                       # in K
KC = 273.15
AIR_HEAT_CAPACITY = 1005            # in J/kg/k
M = 60
H = 3600

#=============================================================#
#       CLASSES & INSTANCES
#=============================================================#

@dataclass(frozen=True)
class Materials(StrEnum):
    AIR = auto()
    FOOD = auto()
    FOOD_SURF = auto()
    OVEN = auto()


class Voxel:
    k_stored: float = AMBIENT+KC    # in k
    j_stored: float                 # in J
    capacity: float                 # in J/kg/K
    heat_trans: float               # in j/t/K
    mass: float                     # in kg
    volume: float                   # in cm3
    positioning: np.array
    material: Materials

class Food:
    c_target: float = KC+   96
    t_target: float = t*    20*M
    q10: float = 2
    shape: str = "parallelepiped"
    radius: float | None = None
    length: float = 0.3
    height: float = 0.2
    width: float = 0.15


class Oven:
    power: float = 2500/t
    length: float = 1
    height: float = 0.7
    width: float = 1.15
    wall_thickness: float = 0.1