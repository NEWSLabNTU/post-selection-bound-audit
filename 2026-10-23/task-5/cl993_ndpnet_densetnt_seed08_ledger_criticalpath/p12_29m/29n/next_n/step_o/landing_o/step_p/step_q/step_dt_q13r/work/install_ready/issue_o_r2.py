"""Final PC software-only issue function. Not a CLI or a source of permission.
Only the holder calls this on the separately authenticated direct dispatch and fresh slot.
It consumes the actual order and receipt already read at step zero, never a caller predicate.
"""
from pathlib import Path
from hashlib import sha256
from datetime import datetime,timedelta,timezone
import re,sys
D=Path(__file__).resolve().parent
T=D.parents[10]
ENTRY='1dc6296226ba85a946a3519e47bedf59dcd28f22a3170818534c4be06416020d'
def check(test,key):
    if not test:raise ValueError(key)
def sha(b):return sha256(b).hexdigest()
check(sha((D/'contact_o.py').read_bytes())==ENTRY,'contact')
sys.path.insert(0,str(D))
import contact_o as z
check(Path(z.__file__)==D/'contact_o.py','origin')
x,p,j=z.x,z.p,z.j
DOC='INSTALL_ACCESS_DT31B3_r2.md'
RC='CLAIMS_INSTALL_ACCESS_DT31B3_r2.txt'
def section(user):
    parent=p.private_root(user)
    return parent.with_name(parent.name+'_support')
def keypath(path):return 'T5\\'+str(path.relative_to(T))
def verify_attachment(user,root,self_pin):
    with p.held(section(user),user):
        def read(name,generated=False):
            path=section(user)/name
            lock=x.inherited if generated else p.held
            with lock(path,user,False):return path.read_bytes()
        page=read(DOC)
        ack=read(RC,True)
        h=read('draft_r2.sha').decode('ascii')
        check(h==sha(page) and read('attested_r2.json')==j.wire(dict(document=h,receipt=sha(ack),issuer=self_pin)),'private-seal')
        rows=ack.decode('utf-8-sig').splitlines()
        check(rows[1]=='draft sha256 after fill: '+h and rows[-1]=='RESULT: PASS','private-review')
        scope=page.decode('utf-8')
        fixed={D/'issue_o_r2.py':self_pin,D/'contact_o.py':ENTRY,root/'ssh_log.py':j.BASE,root/'INSTALL_31B3.sh':j.PIN}
        fixed.update({D.parent/name:h for name,h in z.PINS.items()})
        for path,identity in fixed.items():
            row=' | exec | '+keypath(path)+' | '+identity
            check(sum(line.endswith(row) for line in scope.splitlines())==1,'private-role')
            check(sha(path.read_bytes())==identity,'execution-pin')
        check('RUN | 241 | '+keypath(root/'INSTALL_31B3.sh') in scope,'fixed-call')
def slot(doc,at):
    # The coordinator supplies one non-overlapping administrative registration, in the original order.
    text=doc.decode('utf-8-sig').split(chr(96)*3+'claims',1)[0]
    rows=[s for s in text.splitlines() if s.strip().startswith('DT31B3_SW_SLOT ')]
    check(len(rows)==1,'registration-count')
    parts=rows[0].strip().split()
    check(len(parts)>=7 and parts[:5]==['DT31B3_SW_SLOT','P12_DT_INSTALL_31B03','P12_DT_31B_AUDIT03','1','180'],'slot')
    check(all(re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00',s) for s in parts[5:7]),'timestamp')
    check(all(re.fullmatch(r'(?:\[C\d+\])+[。.]?',s) for s in parts[7:]),'tail')
    start,end=map(datetime.fromisoformat,parts[5:7])
    check(start<=at<end,'outside-slot')
    return j.key(int(parts[3]),parts[1],'software'),int(parts[4])
def resolve(doc,proof,order_pin,proof_pin,self_pin,at):
    # The full expected digests must be supplied from the authenticated separate handoff.
    z.check_original(doc,order_pin,proof,proof_pin,ENTRY)
    check(j.digest(self_pin) and self_pin==sha(Path(__file__).read_bytes()) and
          self_pin in doc.decode('utf-8-sig'),'issuer')
    key,timeout=slot(doc,at)
    return j.wire(dict(key=key,order=sha(doc),claims=sha(proof),wrapper=j.BASE,request=j.PIN,
                       entry=ENTRY,host=j.HOST,timeout=timeout))
def on_shift(*,doc,proof,order_pin,proof_pin,self_pin):
    """Authorized custodian only after checking owner message, release, no revocation,
    no other slot or in-flight attempt, original PC, network and direct current handoff.
    No time input, response callback, host, command or identifier is caller-selectable.
    """
    z.flags()
    def independent(_untrusted_comparison):
        user=p.s.owner()
        root=p.private_root(user)
        verify_attachment(user,root,self_pin)
        z.opening(root,user)
        return resolve(doc,proof,order_pin,proof_pin,self_pin,datetime.now(timezone.utc))
    return z.after_handoff(doc=doc,doc_pin=order_pin,proof=proof,proof_pin=proof_pin,
                           code_pin=ENTRY,verified_current=independent)
