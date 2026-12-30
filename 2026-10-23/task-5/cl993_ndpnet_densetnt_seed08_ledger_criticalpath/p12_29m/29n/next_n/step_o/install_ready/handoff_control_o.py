"""In-memory adapter between the custodian's first audit and build_clean.render.
No authority, allocation, receipt reader, file emitter or transport. Its arguments are
the *already authenticated* in-lock administrative bytes, not a self-authenticating grant.
The real issuer still holds the unchanged lock and calls custody_o.before for slot two.
"""
from pathlib import Path
from hashlib import sha256
import sys
D=Path(__file__).resolve().parent
def check(x,k):
    if not x:raise ValueError(k)
def bind(path,h):
    check(path.resolve()==path and sha256(path.read_bytes()).hexdigest()==h,'software')
bind(D/'build_clean.py','35a34cd9e59418dc29ec47af1164df66fd25114ef6848b485cfef9798aa99c79')
bind(D.parent/'journal_o.py','fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc')
sys.path[:0]=[str(D),str(D.parent)]
import journal_o as j, build_clean
check(Path(j.__file__)==D.parent/'journal_o.py' and Path(build_clean.__file__)==D/'build_clean.py','origin')
ORDER='4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b'
PROOF='baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d'
ENTRY='234bfc3473dc4d2f905045a47546202ccbdf99f21500b4b26c1999e97f348144'
def installation(*,issued,registration,wait,retained,receipt):
    check(all(type(v) is bytes for v in (issued,registration,wait,retained,receipt)),'original-bytes')
    key=j.key(1,'P12_DT_INSTALL_29O01','software')
    check(issued==j.wire(dict(key=key,release=ORDER,request=j.PIN,wrapper=j.BASE,timeout=180)),'issue')
    check(registration==j.wire(dict(key=key,order=ORDER,claims=PROOF,wrapper=j.BASE,request=j.PIN,
                                    entry=ENTRY,host=j.HOST,timeout=180)),'registered')
    check(wait==j.wire(dict(outer=0)),'wait')
    obj=j.json.loads(retained)
    check(type(obj) is dict and j.wire(obj)==retained and set(obj)=={'outer','issued','evidence'}
          and type(obj['outer']) is int and obj['outer']==0 and obj['issued']==j.sha(issued),'retained')
    evidence=obj['evidence']
    check(type(evidence) is list and len(evidence)==1,'single')
    item=evidence[0]
    check(type(item) is dict and set(item)=={'number','exit','start','end','fields'}
          and type(item['number']) is int and item['number']==1 and type(item['exit']) is int
          and item['exit']==0,'successful')
    a,b=(j.datetime.datetime.fromisoformat(item[k]) for k in ('start','end'))
    check(a.tzinfo and b.tzinfo and a<=b,'time')
    fields=item['fields']
    check(type(fields) is dict and set(fields)==j.FILES and all(j.digest(h) for h in fields.values())
          and fields['stderr.txt']==j.sha(b''),'audit')
    check(fields['stdout.txt']==j.sha(receipt),'receipt-origin')
    return fields['stdout.txt']
def prepare(*,issued,registration,wait,retained,receipt,control,control_pin,python_pin,
            grant,generation,confirmed_row,now_ns):
    receipt_pin=installation(issued=issued,registration=registration,wait=wait,
                             retained=retained,receipt=receipt)
    return build_clean.render(receipt=receipt,receipt_pin=receipt_pin,install_pin=j.PIN,
        control=control,control_pin=control_pin,python_pin=python_pin,grant=grant,generation=generation,
        confirmed_row=confirmed_row,now_ns=now_ns)
