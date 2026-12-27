set -eu
umask 077
ulimit -c 0
nice -n 19 ionice -c3 /usr/bin/python3 -IB - <<'K2_ONLY'
"""Internal CL436 K2 projection. Only the fixed 7 files on 241. No recomputation."""
import hashlib,json,math,os,re,socket,sys
from pathlib import Path
ROOT=Path('/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root')
TERMINAL='200b13d1eb4fd3d6e5d7e47302a5520fb40b588459da1b5f718215eab781ac43'
STATUS='e39a344ffed02b3e175538614dd3a032aa020820890c871493bb1083d482a47c'
RELEASE='6477f2e2a488012f1b903c19820f81a4f8c277b2538e10da66bfc8ec9e607588'
PINS={
 '20261006':'95823ff704d969d80bb465cea7b4186095c9047d3ac25529bb9112f5687d7921',
 '20261007':'97c3cb0e643f912e2bb94e00159e71bac06dfa9980971b15ed6ab73ba2637147',
 '20261008':'9f5a352a2c24ebb606829fb1e95612f71b7eed796264d150d3ae71683e0f6256'}
KEYS=tuple('alignment_'+a+'_'+b for a in ('raw','abstain')
           for b in ('D','U1','U32','Uall','U1_minus_D','U32_minus_U1','Uall_minus_U32'))
def need(v):
    if not v:raise ValueError('identity or schema')
def unique(pairs):
    d=dict(pairs)
    need(len(d)==len(pairs))
    return d
def parse(b):return json.loads(b,object_pairs_hook=unique)
def checked(path,pin):
    q=ROOT/path
    need(q.resolve(strict=True)==q and q.is_file())
    b=q.read_bytes()
    need(hashlib.sha256(b).hexdigest()==pin)
    return b
def lookup(raw,name):
    sums={}
    for line in raw.decode('utf8').splitlines():
        if not line.strip():continue
        pin,key=line.split(None,1)
        key=key.strip()
        need(key not in sums and re.fullmatch('[0-9a-f]{64}',pin))
        sums[key]=pin
    return sums[name]
def cell(st,k):
    if k not in st:return dict(status='missing')
    v=st[k]
    n=v['n']
    need(type(n) is int and 0<=n<=5858)
    if n<=4:
        need(v.get('suppressed_small_cell') is True and v['units']==n)
        return dict(n=n,status='suppressed',suppressed_small_cell=True)
    need(v.get('suppressed_small_cell',False) is False)
    out=dict(n=n,mean=v.get('mean'),ci95=v.get('ci95'))
    ci=out['ci95']
    need(ci is None or (type(ci) is list and len(ci)==2))
    values=[out['mean']]+(ci if ci is not None else [None,None])
    need(all(t is None or (type(t) in (int,float) and math.isfinite(t)) for t in values))
    return dict(out,status='available' if None not in values else 'unavailable')
def project(read,sp,pins):
    states=parse(read('run/STATUS.json',sp))['seeds']
    need(set(states)==set(pins)==set(PINS))
    seeds={}
    for seed,h in pins.items():
        item=states[seed]
        need(item['state']=='complete' and item['products_sha256']==h)
        base='seed/'+seed+'/'
        name=base+'SEED_AGGREGATES.json'
        pin=lookup(read(base+'SHA256SUMS.txt',h),name)
        a=parse(read(name,pin))
        need(a['seed']==int(seed) and a['release']['release_sha256']==RELEASE)
        gate=a['gate']['pass']
        need(type(gate) is bool)
        row=dict(state='complete',products_sha256=h,seed_aggregates_sha256=pin,gate={'pass':gate})
        if gate:
            st=a['items_1_8']
            need(type(st) is dict)
            row['items_1_8']={k:cell(st,k) for k in KEYS}
        seeds[seed]=row
    return dict(terminal_sha256=TERMINAL,status_sha256=sp,release_sha256=RELEASE,
                unit='mm',n_unit='scenes',support='L>=32',slots=14,seeds=seeds)
if __name__=='__main__':
    try:
        need(sys.flags.isolated and sys.dont_write_bytecode and socket.gethostname()=='newslab-server-241' and os.getuid()==1000090)
        payload=json.dumps(project(checked,STATUS,PINS),allow_nan=False,sort_keys=True,separators=(',',':'))
    except Exception:
        sys.exit('CL436 K2 sealed: identity or schema discrepancy')
    print(payload)
K2_ONLY
