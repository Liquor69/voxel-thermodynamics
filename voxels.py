from turtle import width

from settings import *
import numpy as np

def set_grid(resolution, oven):
    x_len = oven.hwidth  * 2
    y_len = oven.hheight * 2
    z_len = oven.hdepth * 2
    nx = int(np.ceil(x_len * resolution))
    ny = int(np.ceil(y_len * resolution))
    nz = int(np.ceil(z_len * resolution))
    x, y, z = np.indices((nx, ny, nz))
    return x, y, z
    

def grid(oven, food):
    x, y, z = set_grid(RESOLUTION, oven)
    nx, ny, nz = x.shape
    
    wall_vox = int(np.ceil(oven.wall_thck * RESOLUTION))

    cx = food.x_pos * RESOLUTION
    cy = food.y_pos * RESOLUTION
    cz = food.z_pos * RESOLUTION

    hwidth = food.width * RESOLUTION
    hheight = food.height * RESOLUTION
    hdepth = food.depth * RESOLUTION

    if not all(0 <= position <= 1 for position in (oven.hsx, oven.hsy, oven.hsz)):
        raise ValueError("Heat-source positions hsx, hsy and hsz must be within 0..1")

    hsx = int(np.rint(oven.hsx * (nx - 1)))
    hsy = int(np.rint(oven.hsy * (ny - 1)))
    hsz = int(np.rint(oven.hsz * (nz - 1)))
    hss = int(np.ceil(oven.hss * RESOLUTION))

    is_oven = (
        (x < wall_vox) | (x >= nx - wall_vox) |
        (y < wall_vox) | (y >= ny - wall_vox) |
        (z < wall_vox) | (z >= nz - wall_vox)
    )

    is_food = (
        (np.abs(x - cx) <= hwidth) &
        (np.abs(y - cy) <= hheight) &
        (np.abs(z - cz) <= hdepth)
    )

    material_matrix = np.select([is_oven, is_food], 
                         [Materials.OVEN, Materials.FOOD],
                         default=Materials.AIR)

    hsc = np.s_[
        max(0, hsx - hss):min(nx, hsx + hss),
        max(0, hsy - hss):min(ny, hsy + hss),
        max(0, hsz - hss):min(nz, hsz + hss),
    ]
    hs_mask = np.zeros_like(is_oven, dtype=bool)
    hs_mask[hsc] = is_oven[hsc]

    cp_index = np.array([
        AirThermics.cp, 
        FoodThermics.cp,
        OvenThermics.cp
    ], dtype=np.float32)
    d_index = np.array([
        AirThermics.d,
        FoodThermics.d,
        OvenThermics.d
    ], dtype=np.float32)
    k_index = np.array([
        AirThermics.k,
        FoodThermics.k,
        OvenThermics.k
    ], dtype=np.float32)
    mcps = cp_index[material_matrix]
    ds = d_index[material_matrix]
    ks = k_index[material_matrix]

    ts = np.full_like(material_matrix, AMBIENT, dtype=np.float32)

    return mcps, ds, ks, ts, hs_mask
