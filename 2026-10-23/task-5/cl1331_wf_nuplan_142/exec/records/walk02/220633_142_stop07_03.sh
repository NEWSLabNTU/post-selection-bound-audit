nvidia-smi -L >/dev/null
/usr/bin/python3 -I -B - <<'P'
import json,glob
D='/tmp3/thsxw_wf/cl788/full02_20261130_r6'
def walk(x,p=''):
    if isinstance(x,dict):
        for k,v in x.items():
            if any(w in str(k).lower() for w in ('mem','mib','peak','reserved','alloc')) and not isinstance(v,(dict,list)): print('   ',p+'/'+str(k),v)
            walk(v,p+'/'+str(k))
    elif isinstance(x,list) and x and isinstance(x[0],dict): walk(x[0],p+'[0]'); walk(x[-1],p+'[-1]')
for f in sorted(glob.glob(D+'/seed_*/formal.gpu.json')+glob.glob(D+'/seed_*/model_check.gpu.json')+glob.glob(D+'/seed_*/formal.gpu.before.json')):
    d=json.load(open(f)); print(f[len(D):], [k for k in d][:14] if isinstance(d,dict) else type(d).__name__); walk(d)
P
nvidia-smi --query-compute-apps=pid,used_memory --format=csv,noheader; date +%T