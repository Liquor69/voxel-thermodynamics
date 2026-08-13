from dataclasses import dataclass
from enum import IntEnum

from numpy import float16

#=============================================================#
#       ENVIRONMENT SETTINGS
#=============================================================#

AMBIENT = 293.15                       # in K
KC = 273.15
AIR_HEAT_CAPACITY = 1005            # in J/kg/k
M = 60
H = 3600

#=============================================================#
#       RUNTIME SETTINGS
#=============================================================#

TICKRATE = 20                       # in t/s
TIMERATE = 10                       # in s/s
DURATION = 60*M
RESOLUTION = 100                    # in vox/m
t = TICKRATE
ticks = 0
dt = 1 / TICKRATE

@dataclass(frozen=True)
class Materials(IntEnum):
    AIR = 0
    FOOD = 1
    OVEN = 2

#=============================================================#
#       THERMAL PROPERTIES
#=============================================================#

@dataclass(frozen=True)
class AirThermics:
    cp: float16 = 1005.0         # J/(kg*K), specific heat capacity
    d: float16 = 1.20             # kg/m^3, density
    k: float16 = 0.026 # J/(tick*m*K), thermal conductivity

@dataclass(frozen=True)
class FoodThermics:
    cp: float16 = 2700.0         # J/(kg*K), specific heat capacity
    d: float16 = 600.0            # kg/m^3, apparent bread density
    k: float16 = 0.15  # J/(tick*m*K), thermal conductivity

@dataclass(frozen=True)
class OvenThermics:
    cp: float16 = 500.0           # J/(kg*K), specific heat capacity
    d: float16 = 7900.0          # kg/m^3, stainless-steel density
    k: float16 = 16.0  # J/(tick*m*K), thermal conductivity

#=============================================================#
#       SHAPES
#=============================================================#

@dataclass(frozen=True)
class Food:
    shape: str = "prpd"
    radius: float16 | None = None
    width: float16 | None = 0.15
    height: float16 | None = 0.2
    depth: float16 | None = 0.3
    x_pos: float16 = 0.35
    y_pos: float16 = 0.25
    z_pos: float16 = 0.25

@dataclass(frozen=True)
class Oven:
    power: float16 = 2500
    hwidth: float16 = 0.5*     0.7
    hheight: float16 = 0.5*    0.5
    hdepth: float16 = 0.5*     0.5
    wall_thck: int = 0.03
    hsx: float16 = 1 # relative heat-source position along x, 0..1
    hsy: float16 = 0.5 # relative heat-source position along y, 0..1
    hsz: float16 = 0.5 # relative heat-source position along z, 0..1
    hss: float16 = 0.1 # heat source size, m

