"""Static reference only, never an observation of an installed instance.
Accept no external arguments. Do not build or issue any receipt on disk.
"""
import base64,hashlib,json,re
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
files={"27":["cl1328_keyan10/wf/dispatch28.sh","0b60257a609730e9dde2bc145c2d800f0efe1b493349248b08a401117cd31380"],"30":["cl1328_keyan10/wf/receive28.sh","84a09e5be2e17ebcc020cff0e18f39f1165e96e05ebf72d3e0e8b06e01abee5b"],"31":["cl1328_keyan10/wf/progress28.sh","f08cc5be43e334ace2baf2c1792b3fc43324fd24ae5683f9969734136d19eea0"]}

def sha(x):
    return hashlib.sha256(x).hexdigest()

def check(name,expected,observed):
    print(name,'expected',expected,'observed',observed,'MATCH' if observed==expected else 'HOLD',file=o,flush=True)
    if expected!=observed:
        raise SystemExit(2)

def program(n):
    f,d=files[str(n)]
    b=(T/f).read_bytes()
    check("public program "+str(n),True,sha(b)==d)
    return b.splitlines()

def reference():
    send=program(27)
    checks=program(30)
    progress=program(31)
    handler,reader=(base64.b64decode(send[i-1],validate=True) for i in (12,15))
    src=reader.decode('utf-8').splitlines()
    for n in (19,*range(32,44),168):
        s=src[n-1]
        if len(s)<240 and not re.search('/home/|/mnt/|[a-f0-9]{24,}',s):
            print('writer',n,s,file=o)
    # Reference comes from the original receive script and original code ONLY.
    # It makes no statement about success of that command or a historical file.
    p=re.fullmatch(rb"need\(s\['pid'\]==([0-9]+)\)",checks[24].strip())
    u=re.fullmatch(rb"need\(c\['use'\]==a\['use'\]==u\['approved'\]\['aggregate'\]=='([a-f0-9]{64})'\)",checks[42].strip())
    check('fixed parent in the received command',True,p is not None)
    check('fixed use in the received command',True,u is not None)
    peer=re.search(rb"int\(st\[1\]\)==([0-9]+) and ",progress[39])
    check('expected direct parent in original progress code agrees with receive code',True,
          peer is not None and peer.group(1)==p.group(1))
    check('same parent by construction',True,'ppid=os.getpid()' in src[165])
    check('registered child directly forked',True,'pid=os.fork()' in src[169] and "facts['pid']==pid" in src[181])
    check('writer fields',True,"save('CPU.parent27',dict(handler=handler,receiver=receiver,use=approval_pin,pid=ppid))" in src[167])
    check("receiver code named by handler",True,sha(reader).encode() in handler)
    in_memory=dict(handler=sha(handler),receiver=sha(reader),use=u.group(1).decode('ascii'),pid=int(p.group(1)))
    raw=(json.dumps(in_memory,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
    # A domain tag keeps this PC reference distinct from any genuine file pin.
    print('EXPECTED_SIZE',len(raw),file=o)
    print('SOFTWARE_ONLY_REFERENCE',sha(b'WF29B-code-reference\x00'+hashlib.sha256(raw).digest()),file=o)
    print('RESULT: PASS',file=o)

if __name__=='__main__':
    with (D/'records/reference.txt').open('x',encoding='utf8',newline='\n') as o:
        reference()
