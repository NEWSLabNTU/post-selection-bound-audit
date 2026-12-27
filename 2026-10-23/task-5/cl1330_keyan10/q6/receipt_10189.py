"""Read only the external administrative ledger counts, receipt state and frame kinds."""
from pathlib import Path
import hashlib,json,sqlite3,struct
d=Path(__file__).resolve().parent
t=d.parents[1]
w=d/'station/Q6-CL1330-a01'
l=t/'cl131_post_seed2_tools/phase_b/ssh_log/10189_10.4.42.241'
p=d/'station/external.sqlite'
H=lambda b:hashlib.sha256(b).hexdigest()
h=H(p.read_bytes())
if any(p.with_name(p.name+s).exists() for s in ('-journal','-wal','-shm')):raise ValueError('receipt in progress')
c=sqlite3.connect(p.as_uri()+'?mode=ro&immutable=1',uri=True)
try:
    c.execute('PRAGMA query_only=ON')
    for table in ('intent30','evaluation','journal','events30','counted','external30'):
        print(table,c.execute('SELECT count(*) FROM '+table).fetchone()[0])
    for state,admin,x,y,b in c.execute('SELECT state,admin,length(sig0),length(sig1),bound is null FROM intent30'):
        print('intent',state,'order',H(admin),'match',admin==(w/'order.json').read_bytes(),'signature byte counts',x,y,'unbound',bool(b))
finally:c.close()
if h!=H(p.read_bytes()):raise ValueError('db changed')
print('external',h)
print('desktop',H((t/'cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md').read_bytes()))
print('entry',H((w/'entry').read_bytes().rstrip(b'\r\n')))
print('parked receipt complete',[(w/n).exists() for n in ['parked.json','receipt.json','complete.json']])
raw=(l/'stdout.txt').read_bytes()
if H(raw)!='51764c2a1b1b28fcd57489f2aad0216d367aaa7ab03fedf9c7eeca36751062f9':raise ValueError('channel')
while raw:
    length=struct.unpack('!I',raw[:4])[0]
    if not 0<length<=len(raw)-4:raise ValueError('frame length')
    nonce,kind,fields=json.loads(raw[4:4+length])
    print('administrative frame',kind,length)
    raw=raw[4+length:]
print('remote',json.loads((l/'meta.json').read_bytes())['rc'],(l/'stderr.txt').read_text().strip())
