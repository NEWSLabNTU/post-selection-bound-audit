# step 1, read only: digests, counts, sizes; no window key, recording, day or time stamp is printed
date -Iseconds; nvidia-smi --query-gpu=index,memory.free,memory.used,utilization.gpu --format=csv,noheader; df -B1 --output=target,avail /home /mnt/evo; free -g | sed -n 2p; nproc; uptime
W=/home/thsxw/cl999_ho7b_decision
echo "H5 $(stat -c '%s bytes mode %a mtime %y ctime %z' /home/thsxw/cl999_heldout_build/h5/0.h5)"
for s in 20261006 20261007 20261008; do d=$W/ledger_s$s; for f in HEADER.json LEDGER.jsonl; do echo "ledger $s $f $(sha256sum $d/$f | cut -c1-64)"; done
 echo "ledger $s rows $(wc -l < $d/LEDGER.jsonl) files $(find $d -type f | wc -l) bytes $(du -sb $d | cut -f1)"; echo "handoff $s $(sha256sum $W/inputs/handoffs/s$s.bin | cut -c1-64)"; done
for f in HEADER.json WINDOWS.jsonl; do echo "cache $f $(sha256sum $W/cache/$f | cut -c1-64)"; done
echo "cache files $(find $W/cache -type f | wc -l) bytes $(du -sb $W/cache | cut -f1)"
/usr/bin/python3 -I -S -B - <<'PY'
import hashlib, json, os
W='/home/thsxw/cl999_ho7b_decision'
H=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
r=W+'/private_ho7b_a1'; print('a1 seal_manifest', H(r+'/seal_manifest.json')); m=json.load(open(r+'/seal_manifest.json'))
t=dict(m['shared'])
for s,e in m['systems'].items(): t['system_%s.npz'%s]=e['system_npz']; t['displacement/%s.json'%s]=e['displacement_json']
for k,v in sorted(t.items()): print('a1', k, 'equal' if H(r+'/'+k)==v else 'DIFFERENT', v, os.path.getsize(r+'/'+k))
print('a1 PUBLIC', H(r+'/PUBLIC.json')); print('a1 trace', H(r+'/read.trace'))
r=W+'/private_ho7b_v0L_a1'; print('v0L manifest', H(r+'/v0L_manifest.json'))
for k,v in json.load(open(r+'/v0L_manifest.json')).items(): print('v0L', k, 'equal' if H(r+'/'+k)==v else 'DIFFERENT', v)
def red(x,d=0):
    if isinstance(x,dict): return {k: red(v,d+1) for k,v in x.items()} if d<3 else '{%d}'%len(x)
    if isinstance(x,list): return '[%d]'%len(x)
    if isinstance(x,str): return x if len(x)<=20 or (len(x)==64 and x.isalnum()) else '<str %d>'%len(x)
    return x
for s in ('20261006','20261007','20261008'): print('header', s, json.dumps(red(json.load(open(W+'/ledger_s%s/HEADER.json'%s)))))
print('cache header', json.dumps(red(json.load(open(W+'/cache/HEADER.json')))))
row=json.loads(open(W+'/ledger_s20261006/LEDGER.jsonl').readline()); print('ledger row fields', {k: type(v).__name__ for k,v in row.items()})
row=json.loads(open(W+'/cache/WINDOWS.jsonl').readline()); print('cache row fields', {k: type(v).__name__ for k,v in row.items()})
for root in (W+'/code_r3', '/home/thsxw/cl999_glue_rehearsal/join_build/bound', W+'/code_g1'):
    for d,_,fs in os.walk(root):
        for f in sorted(fs):
            p=os.path.join(d,f)
            if f.endswith('.py'): print('CODE', H(p), p)
            else: print('other', os.path.getsize(p), os.path.relpath(p, root) if f.endswith(('.sh','.json','.md','.txt')) else '<%s>'%os.path.splitext(f)[1])
PY
ls $W | sed -E 's/[0-9]{4}\.[0-9]{2}\.[0-9]{2}.*/<masked>/'
ls -ld /home/thsxw/cl131/cl1005_multiobj; ls /home/thsxw/cl131/cl1005_multiobj
