import sys
sys.path.insert(0,"inputs05.zip")
import combo05 as c
for seed in c.SEEDS:
    ws,a=c.make_inputs(seed)
    # insert your synthetic serialization round trip here
    plans=c.preflight(seed,ws,a)
    assert len(plans)==2
print('synthetic preflight PASS')
