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
bind(D/'build_clean.py','0cf3b06e45ddcaac910df5b7a7a03b44b30e1f5b42154411084054938c46b433')
bind(D.parent/'journal_o.py','93639411884a996c982759b963af1931b52080e6dfa723f3b9bad07688ecf0c4')
sys.path[:0]=[str(D),str(D.parent)]
import journal_o as j, build_clean
check(Path(j.__file__)==D.parent/'journal_o.py' and Path(build_clean.__file__)==D/'build_clean.py','origin')
ORDER=PROOF=None
SW_ISSUER='373bfd9c2e56c91a1c64c130c79a91c681a43f102ef96bdaaea44e62129905a9'
def bind_signed_install(*,doc,proof,order_pin,proof_pin):
    """Bind the separately authenticated current installation in a fresh process.
    Not a call to the issuing entry. The signed interval is parsed as history here.
    Actual issue time is checked by the installer and the unique original journal.
    """
    global ORDER,PROOF
    check(ORDER is PROOF is None,'single-binding')
    bind(D/'issue_o_r2.py',SW_ISSUER)
    import issue_o_r2 as sw
    check(Path(sw.__file__)==D/'issue_o_r2.py' and sw.j is j and sw.ENTRY==ENTRY,'issuer')
    sw.z.check_original(doc,order_pin,proof,proof_pin,ENTRY)
    text=doc.decode('utf-8-sig')
    check(SW_ISSUER in text,'issuer-pin')
    rows=[s.split() for s in text.split(chr(96)*3+'claims',1)[0].splitlines()
          if s.strip().startswith('DT30A1_SW_SLOT ')]
    check(len(rows)==1 and len(rows[0])>=7,'install-slot')
    parts=rows[0]
    check(parts[:5]==['DT30A1_SW_SLOT','P12_DT_INSTALL_30A01','P12_DT_30A_AUDIT01','1','180'],'install-role')
    check(all(sw.re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00',s) for s in parts[5:7])
          and all(sw.re.fullmatch(r'(?:\[C\d+\])+[。.]?',s) for s in parts[7:]),'signed-interval')
    check(sw.datetime.fromisoformat(parts[5])<sw.datetime.fromisoformat(parts[6]),'interval')
    ORDER,PROOF=order_pin,proof_pin
ENTRY='47fbcd386b2bae3d5d6128399b23c8a4adeb2fb12c1ba23265b279ed32cb82e8'
def installation(*,issued,registration,wait,retained,receipt):
    check(j.digest(ORDER) and j.digest(PROOF),'unbound-install')
    check(all(type(v) is bytes for v in (issued,registration,wait,retained,receipt)),'original-bytes')
    key=j.key(1,'P12_DT_INSTALL_30A01','software')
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
