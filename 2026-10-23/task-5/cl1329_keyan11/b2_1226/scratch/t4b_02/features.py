import hashlib
from cl131 import cache_build
COUNTS = ("N_w_div_100", "L_w_div_100", "v0")
S0_NAMES = tuple("s0_%d" % k for k in range(3))

ALL_NAMES = ("ego_speed_last2", "ego_path_len", *COUNTS, *S0_NAMES)
