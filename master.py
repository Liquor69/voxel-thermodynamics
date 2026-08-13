from settings import *
from voxels import *
from ticks import *
from multiprocessing import Queue

#=============================================================#
#       INITIALIZATION
#=============================================================#

oven = Oven()
food = Food()

mcps, ds, ks, ts, hs_mask = grid(oven, food)
setup = initialize(mcps, ds, ks, ts, hs_mask, oven)

#=============================================================#
#       RUNTIME
#=============================================================#

while ticks < DURATION * TICKRATE:
    ts, kfs, efs = next_tick(setup, ts)

    if ticks % (TICKRATE) == 0:
        with np.printoptions(precision=1, suppress=True):
            print(ts[60:70, 25, 25])
    ticks += 1
