"""PixCut media geometry: the 1200x2100 print raster and its true size on paper."""

MEDIA_W, MEDIA_H = 1200, 2100             # the print raster, nominally 4x7" @ 300dpi
RASTER_PPM = 300.0 / 25.4                 # px per raster-mm: the unit to_cut was fitted in
# The printer overscans for borderless output; a 134x21 mm CD label cut at 136x21.4.
OVERSCAN_X, OVERSCAN_Y = 21.4 / 21.0, 136.0 / 134.0          # cross, feed
PPM_X, PPM_Y = RASTER_PPM / OVERSCAN_X, RASTER_PPM / OVERSCAN_Y   # px per physical mm
INSET_PX = 60                             # cutter-reachable inset top/left/right; bottom is 0
SPUR_MM = 1.3                             # generate_cut's overcut-tab arm length


def px_x(mm): return mm * PPM_X
def px_y(mm): return mm * PPM_Y
def mm_x(px): return px / PPM_X
def mm_y(px): return px / PPM_Y


def phys_to_raster_mm(x_mm, y_mm):
    """Physical paper mm -> the raster-mm space to_cut expects."""
    return x_mm / OVERSCAN_X, y_mm / OVERSCAN_Y
