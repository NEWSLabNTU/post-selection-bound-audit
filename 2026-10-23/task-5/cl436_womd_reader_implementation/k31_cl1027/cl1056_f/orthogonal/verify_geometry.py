from math import hypot
import generate as g

# Nominal analytic endpoints: construct signed y offset and independent x menu using configured distances.
def ideal_for(offset,shifts):
    assert all(y==0. for x,y in shifts), "replacement axis must be orthogonal"
    val=max([0.]+[abs(offset)-hypot(x,offset-y) for x,y in shifts])
    assert val==0., "P1 menu can capture the directional signal"
    return val

shifts=[(x,0.) for x in g.SHIFTS]
for name,a in g.AMPLITUDES.items():
    for speed in g.SPEEDS:
        for sign in (1,-1):
            print(name,speed,sign,"max_positive_noiseless_menu_gain",ideal_for(g.BIAS[speed]+sign*a,shifts))
mut=shifts.copy(); mut[0]=(0.,g.BIAS[g.SPEEDS[0]]+g.AMPLITUDES["P1a"])
try:
    ideal_for(g.BIAS[g.SPEEDS[0]]+g.AMPLITUDES["P1a"],mut)
except AssertionError:
    print("CL1056_Q2_WRONG_AXIS_REJECTED")
else:
    raise AssertionError("negative control failed")
print("CL1056_Q2_ORTHOGONAL_PASS")
