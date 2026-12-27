set -eu
umask 077
ulimit -c 0
nice -n 19 ionice -c3 /usr/bin/python3 -IB - <<'FDE_ONLY'
"""Owner-internal CL436 signed Amendment 02. Fixed original products only."""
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
AMENDMENT='3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1'
# Existing gate receipt #10414: all three passed. No new read of the gate payload.
GATE_RECEIPT='8a39d132105ec0404fef79a1957b51ca3a3eec092ed0b61607609194a0531d21'
GATES={
 '20261006':'4415c31bfcdbef5fcf018d4fdbd22ec5cfc4534dd0fdb354ab9b41eaa0da9546',
 '20261007':'07fb4f158cfa9744a64649d255251692e8e98855decd8a7637bef4eb67bcd34b',
 '20261008':'993fce4d63db6e589501a008672a2743295b1d6d6349c05542567f5f46c3a75b'}
END={
 '20261006':'f03e79cff6918eefead6f86cc95d3be7deeef2c3492748102f7ca29ad0bbad25',
 '20261007':'91b51c9ad3b1bfb1a5e5372b2f7aca2cf5edf70e31a3aad3b04b339f8e5e48c5',
 '20261008':'0e770fdd22623d7cfb147a7a57406442c10d6b8437f761bb6fda52cb3b814d2e',
 'joint':'7b4bca486066cfa01bd9df5f980124817ca9693d9490bbb0a3ae9b073377e70b'}
PAIRS=('W4_FDE','W2_FDE')
ALL=('E_FDE','H_FDE','Hdel_FDE')+PAIRS
FILE='ENDPOINT_AGGREGATES.json'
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

def fields(value,seed):
    n=value['support']
    need(type(n) is int and n>0)
    if n<=4:
        need(set(value)=={'support','suppressed_small_cell'} and value['suppressed_small_cell'] is True)
        return dict(support=n,suppressed_small_cell=True)
    keys=('point','unit','support')+(('se_mm',) if seed else ())
    need(set(value)==set(keys) and value['unit']=='mm')
    for k in (('point','se_mm') if seed else ('point',)):
        need(type(value[k]) in (int,float) and math.isfinite(value[k]))
    if seed:need(value['se_mm']>=0)
    return {k:value[k] for k in keys}

def project(read,status,pins,ends):
    states=parse(read('run/STATUS.json',status))['seeds']
    need(set(states)==set(pins)==set(GATES) and set(ends)==set(pins)|{'joint'})
    for s in GATES:
        need(states[s]['state']=='complete' and states[s]['products_sha256']==pins[s])
        prefix='seed/'+s+'/'
        man=read(prefix+'SHA256SUMS.txt',pins[s])
        need(lookup(man,prefix+'SEED_AGGREGATES.json')==GATES[s])
        need(lookup(man,prefix+FILE)==ends[s])
    result={}
    support=None
    for s in (*GATES,'joint'):
        seed=s!='joint'
        keys=ALL if seed else PAIRS
        packet=parse(read(('seed/'+s+'/' if seed else 'joint/')+FILE,ends[s]))
        need(type(packet) is dict and set(packet)<=set(keys))
        row={}
        for key in keys:
            if key not in packet:
                row[key]={'missing':True}
                continue
            cell=fields(packet[key],seed)
            if support is None:support=cell['support']
            need(cell['support']==support)
            row[key]=cell
        result[s]=row
    return dict(verification=dict(terminal=TERMINAL,release=RELEASE,amendment=AMENDMENT,
                status=status,gate_receipt=GATE_RECEIPT,products=pins,endpoints=ends),aggregates=result)

if __name__=='__main__':
    try:
        need(sys.flags.isolated and sys.dont_write_bytecode and socket.gethostname()=='newslab-server-241' and os.getuid()==1000090)
        payload=json.dumps(project(checked,STATUS,PINS,END),allow_nan=False,sort_keys=True,separators=(',',':'))
    except Exception:
        sys.exit('CL436 FDE sealed: identity or schema discrepancy')
    print(payload)
FDE_ONLY
