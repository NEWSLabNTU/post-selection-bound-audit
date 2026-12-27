W=/home/thsxw/cl131/cl1005_multiobj/womd; . $W/v3/env.sh; cd $W/v3
cat > $W/tmp/src1.py <<'P'
import inspect, sys
sys.path.insert(0,'.')
import cl240_core as C, cl259_core as K9, cl243_core as P, cl244_core as Q
for f in (K9.window_realized, C.gains, C.ade_mm, P.best_first, P.dhat, Q.corr_gain, C.top1_xy):
    print('##', f.__module__, f.__name__); print(inspect.getsource(f))
P
python -B $W/tmp/src1.py
python -B - <<'P'
import json
d=json.load(open('/mnt/evo/thsxw/womd_eval/formal_v1/INPUT_SUMMARY.json')); print({k:v for k,v in d.items() if not isinstance(v,(list,dict))})
P
echo "=== state end"
