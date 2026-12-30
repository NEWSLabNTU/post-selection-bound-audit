"""Original custodian, PC review only until separate software-only release.
No CLI. No hidden fallback. The wrapper is the sole transport and owns its full journal.
"""
from pathlib import Path
from hashlib import sha256
import sys,subprocess,datetime
D=Path(__file__).resolve().parent
O=D.parent
def check(test,key):
    if not test:raise ValueError(key)
def sha(b):return sha256(b).hexdigest()
PINS={'custody_o.py':'637d2c66f960b553b9ea70336f37562cdcc80482c78060c4c496b62dd5f90705',
      'journal_o.py':'7241c35ee97e1f6dfd314519cc8091292e636420685905f3a65b4fe51b1e432b',
      'private_o.py':'5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5',
      'seal_o.py':'9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88',
      'tree_o.py':'bc7babc9e315ad7d62bfd9692dbf9489cbeb1200bd47c81bcc112a531594aaf0',
      'control_o.py.in':'958e13b79533b60695ac9e48a8c8ef441cf2d324d60cab1e7ca9e42a5b4edca9'}
def modules():
    for name,h in PINS.items():
        path=O/name
        check(path.resolve()==path and sha(path.read_bytes())==h,'pin-'+name)
modules()
sys.path.insert(0,str(O))
import custody_o as x
p=x.p
j=x.j
for obj in (x,p,j,p.s):
    check(Path(obj.__file__)==O/(obj.__name__+'.py'),'module')
ATTEMPT='P12_DT_INSTALL_29Q05'
KEY=j.key(1,ATTEMPT,'software')
PREP='6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce'
def opening(root,user):
    check({k.name for k in root.iterdir()}==
          {'ssh_log','ssh_log.py','prepared.json','INSTALL_29Q5.sh'},'used-or-unknown')
    check(x.history(root/'ssh_log',user,0)==([],b''),'journal')
    check(sha(x.read(root,user,'ssh_log.py'))==j.BASE,'wrapper')
    b=x.read(root,user,'INSTALL_29Q5.sh')
    check(sha(b)==j.PIN and len(b)==296381,'candidate')
    return b
def flags():
    check(sys.platform=='win32' and __debug__ and sys.flags.isolated and sys.dont_write_bytecode
          and sys.flags.utf8_mode and (sys.version_info.major,sys.version_info.minor)==(3,12),'runtime')
def software_only():
    """The only pre-dispatch check, no registration, no reservation."""
    flags()
    with x.locked() as (root,user):
        opening(root,user)
    return dict(key=KEY.copy(),bytes=296381,request=j.PIN,wrapper=j.BASE,used=False,timeout=180)
def actual_argv(root):
    return (sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',str(root/'INSTALL_29Q5.sh'),'--timeout','180')
def check_original(doc,doc_pin,proof,proof_pin,code_pin):
    check(all(j.digest(v) for v in (doc_pin,proof_pin,code_pin)) and doc_pin!=PREP,'approval')
    check(sha(Path(__file__).read_bytes())==code_pin,'self')
    check(type(doc) is bytes and sha(doc)==doc_pin and type(proof) is bytes and sha(proof)==proof_pin,'dispatch')
    lines=proof.decode('utf-8-sig').splitlines()
    check(lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+doc_pin,'claims')
    text=doc.decode('utf-8-sig')
    check(all(k in text for k in (ATTEMPT,j.DOMAIN,'DenseTNT','180',code_pin,j.BASE,j.PIN)),'dispatch-bindings')
def after_handoff(*,doc,doc_pin,proof,proof_pin,code_pin,verified_current):
    """Later order only. verified_current is supplied by original authenticated custody.
    It must independently check release identity, explicit role, site/time window,
    exclusive slot, no in-flight or revocation, unused original purpose and exact total-index key.
    A template, local proof or the present preparation order never supplies this fact.
    """
    flags()
    check_original(doc,doc_pin,proof,proof_pin,code_pin)
    with x.locked() as (root,user):
        command=opening(root,user)
        modules()
        expected=dict(key=KEY.copy(),order=doc_pin,claims=proof_pin,wrapper=j.BASE,request=j.PIN,
                      entry=code_pin,host=j.HOST,timeout=180)
        bound=verified_current(j.wire(expected))
        check(type(bound) is bytes and bound==j.wire(expected),'current-authority')
        with x.before(root,user,number=1,purpose='software',attempt=ATTEMPT,authorized_key=KEY,
                      release_pin=doc_pin,request=command,expected_pin=j.PIN,timeout=180) as argv:
            check(argv==actual_argv(root),'argv')
            p.write(root/'registration1.json',bound,user)
            # Wait synchronously; timeout is enforced by the unaltered wrapper. No second ssh.
            try:
                result=subprocess.run(argv,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,
                                      stderr=subprocess.PIPE,check=False,shell=False)
            except BaseException:
                p.write(root/'unresolved1.json',b'{"state":"unknown"}',user)
                raise
            for name,b in [('outer1.out',result.stdout),('outer1.err',result.stderr)]:
                p.write(root/name,b,user)
            key,last=x.after(root,user,number=1,outer=result.returncode)
            check(j.wire(key)==j.wire(KEY) and x.read(root,user,'registration1.json')==bound,'registration')
            check(result.stderr==b'' and last['exit']==0,'outer-review')
            check(x.read(root,user,'outer1.out')==result.stdout and
                  x.read(root,user,'outer1.err')==result.stderr,'capture')
            # The admin response is projected only after the full underlying streams match.
            return dict(key=key,start=last['start'],end=last['end'],wrapper_exit=result.returncode,
                        actual_exit=last['exit'],state='SOFTWARE_READ_BACK',files=56,bytes=422679,control=False)
