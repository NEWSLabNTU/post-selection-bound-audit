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
PINS={'custody_o.py':'9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514',
      'journal_o.py':'fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc',
      'private_o.py':'6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314',
      'seal_o.py':'2331461550af5941d2e9652ba152498267f3aacdb16c2c739bde69d5a6b3adfd',
      'tree_o.py':'66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61',
      'control_o.py.in':'e53c3e07b72032483dbb4a84bc2dd3196a934b96fd53b0260f95602d41cd6453'}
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
ATTEMPT='P12_DT_INSTALL_29O01'
KEY=j.key(1,ATTEMPT,'software')
PREP='e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca'
def opening(root,user):
    check({k.name for k in root.iterdir()}==
          {'ssh_log','ssh_log.py','prepared.json','INSTALL_29O.sh'},'used-or-unknown')
    check(x.history(root/'ssh_log',user,0)==([],b''),'journal')
    check(sha(x.read(root,user,'ssh_log.py'))==j.BASE,'wrapper')
    b=x.read(root,user,'INSTALL_29O.sh')
    check(sha(b)==j.PIN and len(b)==294172,'candidate')
    return b
def flags():
    check(sys.platform=='win32' and __debug__ and sys.flags.isolated and sys.dont_write_bytecode
          and sys.flags.utf8_mode and (sys.version_info.major,sys.version_info.minor)==(3,12),'runtime')
def software_only():
    """The only pre-dispatch check, no registration, no reservation."""
    flags()
    with x.locked() as (root,user):
        opening(root,user)
    return dict(key=KEY.copy(),bytes=294172,request=j.PIN,wrapper=j.BASE,used=False,timeout=180)
def actual_argv(root):
    return (sys.executable,'-IB',str(root/'ssh_log.py'),j.HOST,'--script',str(root/'INSTALL_29O.sh'),'--timeout','180')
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
                        actual_exit=last['exit'],state='SOFTWARE_READ_BACK',files=56,bytes=418877,control=False)
