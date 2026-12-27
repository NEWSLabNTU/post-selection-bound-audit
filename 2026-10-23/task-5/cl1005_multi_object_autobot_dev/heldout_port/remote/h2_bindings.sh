# step 1, read only: bindings inside the sealed a1 packages against the files on disk; digests and counts only
date -Iseconds
nice -n 19 /usr/bin/python3 -I -B - <<'PY'
import hashlib, json, sys
try: import numpy as np
except ImportError: print('NO NUMPY in the system python'); sys.exit(3)
print('python', sys.version.split()[0], 'numpy', np.__version__)
W='/home/thsxw/cl999_ho7b_decision'; A=W+'/private_ho7b_a1'
H=lambda p: hashlib.sha256(open(p,'rb').read()).hexdigest()
def load(p):
    z=np.load(p, allow_pickle=False); m=json.loads(bytes(z['metadata']).decode())
    def dec(n):
        if isinstance(n,dict):
            if set(n)=={'array'}: return z[n['array']]
            if set(n)=={'float'}: return float.fromhex(n['float'])
            return {k:dec(v) for k,v in n.items()}
        return [dec(v) for v in n] if isinstance(n,list) else n
    return dec(m)
c=load(A+'/common.npz'); n=len(c['keys'])
print('windows',n,'unique',len(set(c['keys'])),'days',len(set(zip(c['city'],c['day']))),'recordings',len(set(c['recording'])))
for s in ('20261006','20261007','20261008'):
    b=load(A+'/system_%s.npz'%s); a=b['actions']; m=a['M2']; bd=b['bindings']
    print(s,'binding fields',{k:(sorted(v) if isinstance(v,dict) else v if isinstance(v,(int,str)) and len(str(v))<=64 else type(v).__name__) for k,v in bd.items()})
    print(s,'handoff', H(W+'/inputs/handoffs/s%s.bin'%s)==bd['fit_handoff'],'header',H(W+'/ledger_s%s/HEADER.json'%s)==bd['ledger']['ledger_header'],'index',H(W+'/ledger_s%s/LEDGER.jsonl'%s)==bd['ledger']['ledger_index'])
    print(s,'donor map', hashlib.sha256(m['mapping'].astype('<i8').tobytes()).hexdigest()==m['map_sha256'], m['map_sha256'], m['counts'])
    rows={r['window_id']:r for r in map(json.loads,open(W+'/ledger_s%s/LEDGER.jsonl'%s))}; ident=b['action_identity']
    print(s,'per-window shard digests equal', sum(rows[k]['sha256']==ident[k]['sha256'] and rows[k]['cache_npz_sha256']==ident[k]['cache_npz_sha256'] and rows[k]['n_actions']==ident[k]['n_actions'] for k in c['keys']),'of',n,'actions',sum(r['n_actions'] for r in rows.values()))
    print(s,'acted S',int(a['S']['acted'].sum()),'N6',int(a['N6']['acted'].sum()))
PY
echo "rc $?"
