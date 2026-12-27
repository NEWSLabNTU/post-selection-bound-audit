nvidia-smi -L >/dev/null
/usr/bin/python3 -I -B - /home/thsxw/wf_nuplan_7b_walk_02 <<'PYEND'
import glob, json, os, sys
r = sys.argv[1]
out = {}
for p in sorted(glob.glob(r + '/service/ex/*.time.json')):
    n = os.path.basename(p)[:-10]
    d = p.replace('.time.', '.drive.')
    out[n] = dict(json.load(open(p)), drive=json.load(open(d)) if os.path.exists(d) else None)
sizes = {}
for s in ('cache', 's20261006', 's20261007', 's20261008'):
    q = os.path.join(r, s)
    if os.path.isdir(q):
        sizes[s] = [len(os.listdir(q)), sum(e.stat().st_size for e in os.scandir(q))]
st = os.statvfs(r)
print('JSON ' + json.dumps(dict(phases=out, sizes=sizes, free=st.f_bavail * st.f_frsize)))
PYEND
