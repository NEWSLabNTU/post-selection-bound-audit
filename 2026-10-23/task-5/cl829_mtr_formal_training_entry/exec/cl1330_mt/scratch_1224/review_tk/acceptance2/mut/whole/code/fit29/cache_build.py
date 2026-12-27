import numpy as np
CUR=20
PAST=21
def ego_features(s0):
    t, m = np.asarray(s0['obj_trajs'][0], dtype=np.float64), np.asarray(s0['obj_trajs_mask'][0]).astype(bool)
    speed = float(np.hypot(t[CUR, 35], t[CUR, 36])) if m[CUR] else float('nan')
    path = 0.0
    for k in range(1, PAST):
        if m[k] and m[k - 1]:
            path += float(np.hypot(t[k, 0] - t[k - 1, 0], t[k, 1] - t[k - 1, 1]))
    return {'ego_speed_t0_mps': speed, 'ego_hist_path_m': path, 'ego_hist_valid_frames': int(m.sum())}
