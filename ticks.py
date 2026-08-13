from settings import RESOLUTION, dt, dataclass
import numpy as np
from multiprocessing import Pool as p

#=============================================================#
#       CLASSES
#=============================================================#

@dataclass
class TickData:
    interfaces: list
    vcps: np.ndarray
    hs_mask: np.ndarray
    hsef: float # hs energy flux
    efs: np.ndarray
    kfs: np.ndarray
    

#=============================================================#
#       PREPARE TICKS
#=============================================================#

def initialize(mcps, ds, ks, ts, hs_mask, oven):

    h = 1 / RESOLUTION
    area = h**2
    volume = h**3
    half_dist = h / 2

    vcps = mcps * ds * volume
    interfaces = []

    for axis in range(3):

        side_i = [slice(None)] * 3
        side_j = [slice(None)] * 3

        side_i[axis] = slice(None, -1)
        side_j[axis] = slice(1, None)

        side_i = tuple(side_i)
        side_j = tuple(side_j)

        resistance = (half_dist / (ks[side_i] * area) +
                        half_dist / (ks[side_j] * area))
                    
                
        conductance = 1 / resistance

        interfaces.append((side_i, side_j, conductance))

    hs_size = np.count_nonzero(hs_mask)
    if hs_size == 0:
        raise ValueError("Heat source contains no OVEN voxels")

    hsef = (oven.power * dt) / hs_size

    return TickData(
        interfaces=interfaces,
        vcps=vcps,
        hs_mask=hs_mask,
        hsef=hsef,
        efs=np.zeros_like(ts),
        kfs=np.zeros_like(ts)
    )

def next_tick(setup, ts):

    efs = setup.efs
    kfs = setup.kfs

    efs.fill(0)

    for side_i, side_j, conductance in setup.interfaces:

        delta_t = ts[side_j] - ts[side_i]
        flux = conductance * delta_t * dt
        efs[side_i] += flux
        efs[side_j] -= flux
    efs[setup.hs_mask] += setup.hsef

    np.divide(efs, setup.vcps, out=kfs)
    ts += kfs
    return ts, kfs, efs
