from dataclasses import dataclass
import time

AMBIENT = 20
AIR_DENSITY = 1.2
AIR_HEAT_CAPACITY = 1005 # J per kg per C
TICK_RATE = 20 # /s
TIME_RATE = 10
PRINT_RATE = 1 # /s
t = TICK_RATE

ticks = 0

@dataclass
class Oven:

    # state
    curr_temp: float
    on: bool

    # bread
    has_bread: object | None

    # characteristics
    power: float # in j/t
    volume: float # in m3
    heat_trans_rate: float # in j/t/m2
    surf_area: float # in m2

@dataclass
class Bread:
    mass: float # in kg
    surf_area: float
    heat_trans_rate: float # in J/t
    heat_capacity: float # in J/C
    curr_temp: float

def turn_on_off(oven, turn: bool | None):
    if turn == True: oven.on = True
    if turn == False: oven.on = False
    else: turn = turn
    return oven.on

def put_bread(oven, bread):
    oven.has_bread = bread

def oven_ticks(oven: Oven, bread: Bread | None = None):

    # variables
    oven_spec_cap = (
        AIR_DENSITY * oven.volume           # mass
        * AIR_HEAT_CAPACITY                 # capacity of 1C, mass * capacity; J of 1C of total mass
    )

    oven_c_gain = oven.power / oven_spec_cap


    oven_j_loss = (
        oven.surf_area * (oven.curr_temp - AMBIENT) # sufface x temp
        * oven.heat_trans_rate # rate
    ) # in J

    oven_c_loss = oven_j_loss / oven_spec_cap

    # heat loss
    oven.curr_temp -= oven_c_loss

    if oven.on == True:
        oven.curr_temp += oven_c_gain

    if oven.has_bread == bread:
        bread_capacity = (
            bread.mass * bread.heat_capacity
        )

        bread_j_gain = (
            bread.surf_area * bread.heat_trans_rate
            * (oven.curr_temp - bread.curr_temp)
        )

        bread_c_gain = (
            bread_j_gain / bread_capacity
        )

        bread.curr_temp += bread_c_gain



    # bread cooking



oven = Oven(
    curr_temp = AMBIENT,
    on = False,
    has_bread= None,
    power = 2500/t, # in j/t
    volume = 0.07, # in m3
    heat_trans_rate = 5/t, # in C/t
    surf_area = 1 # in m
)
bread = Bread(
    mass = 1, # kg
    surf_area = 0.2, # m2
    heat_trans_rate = 15/t,
    curr_temp = AMBIENT,
    heat_capacity = 2700 # in J/C
)

put_bread(oven, bread)
turn_on_off(oven, True)
         
while ticks < 10**3: 
    oven_ticks(oven, bread)
    print(
    f"{oven.curr_temp:.2f}, {bread.curr_temp:.2f}, {(oven.power)*t:.2f}",
    end="\r",
    flush=True,
    )
    time.sleep(1/TIME_RATE/t)
