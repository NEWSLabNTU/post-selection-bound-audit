"""PC arithmetic only. Consume the approved aggregate after original acceptance.
This bounds point shifts under common fixed actions AND identical additive offsets.
It does not fit anything or tighten simultaneous, selection or bootstrap uncertainty.
"""
from math import isfinite
def bounds(accepted, *, selected_windows=None, total_windows=5858):
    z=accepted['original']['all_windows']
    if z['windows']!=total_windows or z['actions']!=3150786 or total_windows!=5858:
        raise ValueError('support')
    w=z['W_mm']
    if not isfinite(w) or w<0:raise ValueError('invalid displacement')
    n=total_windows if selected_windows is None else selected_windows
    if type(n) is not int or not 0<n<=total_windows:raise ValueError('subset')
    # For an equal-window subset without its exact W, use the full nonnegative sum.
    single=w*total_windows/n
    return dict(A_mm=z['A_mm'],W_mm=w,one_arm_mm=single,two_arm_mm=2*single,
                conditions='Identical window keys, common coordinate frame and targets, first 30 frames, fixed F corrections, each selected raw trajectory is an audited first choice. Conditional subset bound only on verified subset. No refit or reselection.')
