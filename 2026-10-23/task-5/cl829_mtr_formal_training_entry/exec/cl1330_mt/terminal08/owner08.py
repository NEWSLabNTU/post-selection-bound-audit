"""Original PC custodian. Only after the normal final handback.
python -IB owner08.py HANDOFF_STEM HANDOFF_STDOUT_SHA256
The digest is the original deliver receipt. No status probe, fallback or second attempt.
"""
import ast,datetime,hashlib,importlib.util,json,os,re,stat,sys,time
from pathlib import Path
HERE=Path(__file__).resolve().parent
PC=HERE.parent/'link08prod'
RECV=HERE.parent/'receive08'
WIRE='95986ac9186064b0f956e593b290e474c3e626b5612a0eb85c61465ed1901943'
CAP='6921b4dcac72d779e58fb6e668a6a9f611384e241d45cfd69b3c6d86733f704d'
CONTACT='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
EVENT='7b00a069bbe6c57b555148b11d354ce9e0de8f238747f44a6073148e2662ef97'
FIRST='4191993c4da7e45c15cb4e992e4ea1c833375bc75a0fb2c169e9602776225551'
CHALLENGE='4e80a72d49d57a5a80ead6a72a90b43372d6dd49762cfe000724c1be82b42fea'
F='0689f095f00dae8e26cccc1d725d282bb67158d1ec4a6bc6e29ea8621d16c439'
RUN='MT139-CL1311-08-a01'
TAG='closed08_admin30'
SUFFIX=('cmd','input.sha256','out','err','status')
def need(b):
    if not b:raise ValueError('terminal custody stopped')
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(h):return type(h) is str and re.fullmatch('[0-9a-f]{64}',h)
def stamp(s):return s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns
def read(p,h=None):
    need(p.resolve(strict=True)==p)
    s=p.lstat()
    need(stat.S_ISREG(s.st_mode) and s.st_nlink==1 and s.st_size<=2**20)
    with p.open('rb') as f:
        need(stamp(os.fstat(f.fileno()))==stamp(s))
        b=f.read()
        need(stamp(os.fstat(f.fileno()))==stamp(s)==stamp(p.lstat()) and len(b)==s.st_size)
    if h is not None:need(sha(b)==h)
    return b
def path(s):return PC/(TAG+'.'+s)
def exclusive(s,b):
    with path(s).open('xb') as dest:
        need(dest.write(b)==len(b))
        dest.flush()
        os.fsync(dest.fileno())
def instant(s):
    dt=datetime.datetime.fromisoformat(s)
    need(dt.utcoffset() is not None)
    return dt

def handback(parts,pin,prior):
    # Only the authenticated original admin handover command, in its real print order.
    need(set(parts)==set(SUFFIX) and sha(parts['cmd'])==EVENT and digest(pin))
    need(sha(parts['out'])==pin and parts['input.sha256']==sha(b'').encode() and parts['err']==b'')
    start,end,rc=json.loads(parts['status'])
    need(type(rc) is int and rc==0 and instant(start)<=instant(end))
    lines=parts['out'].decode('ascii').splitlines()
    need(len(lines)==14 and instant(lines[0])<=instant(lines[-1]))
    m=re.fullmatch(r'TIME ([0-9]+) PARENT 4021607 (True|False)',lines[1])
    need(m and int(m[1])>int(prior[1].split()[1]))
    # Presence of a PID can reflect reuse. Only actual EXIT and the four rc records count.
    need(lines[2]=='EXIT '+sha(b'0\n')+' 0')
    need(lines[4]==prior[3] and lines[6]==prior[5] and lines[7]==prior[6])
    arms={}
    for role,i in [('formal',3),('certificate',8)]:
        pids=[]
        for phase,j in [('produce',i),('original_readback',i+2)]:
            name=role+'_'+phase
            m=re.fullmatch(name+r' ([1-9][0-9]*) (True|False)',lines[j])
            need(m and lines[j+1].startswith('EXIT_STAGE '))
            e=ast.literal_eval(lines[j+1][11:])
            need(set(e)=={'stage','pid','rc','begin','end','log'} and digest(e['log']))
            need(e['stage']==name and e['pid']==int(m[1]) and type(e['rc']) is int and e['rc']==0)
            need(type(e['begin']) is int and type(e['end']) is int and 0<e['begin']<=e['end'])
            pids.append(e['pid'])
        need(pids[0]!=pids[1])
        if role=='certificate':need(pids[0]==3217429)
        m=re.fullmatch('ARM '+role+r' ([0-9a-f]{64}) \[5858, 3150786\] (\{.*\}) ([0-9a-f]{64})',lines[i+4])
        need(m)
        pins=ast.literal_eval(m[2])
        need(set(pins)=={'HEADER.json','LEDGER.jsonl','READBACK.json','RUN_IDENTITY.json'} and all(map(digest,pins.values())))
        arms[role]=dict(receipt=m[1],pins=pins,runtime=m[3],exits=[0,0])
    need(arms['formal']['receipt']==F and arms['formal']['runtime']==arms['certificate']['runtime'])
    return dict(arms=arms,sha256={k:sha(parts[k]) for k in SUFFIX},begin=start,end=end,exit=0)

def evidence(stem,pin):
    need(re.fullmatch('[A-Za-z0-9_-]{1,96}',stem) and stem.lower()!=TAG.lower() and digest(pin))
    prior=read(PC/'startC08.out',FIRST).decode('ascii').splitlines()
    parts={k:read(PC/(stem+'.'+k)) for k in SUFFIX}
    return handback(parts,pin,prior)

def load(name,folder,pin):
    p=folder/(name+'.py')
    need(name not in sys.modules)
    source=read(p,pin)
    spec=importlib.util.spec_from_file_location(name,p)
    mod=importlib.util.module_from_spec(spec)
    sys.modules[name]=mod
    exec(compile(source,str(p),'exec'),mod.__dict__)
    return mod

class Custodian:
    def __init__(self,cap,wire,stem,pin):
        self.cap,self.wire,self.stem,self.pin=cap,wire,stem,pin
        self.owned=False
    def claim_terminal_once(self,*args):
        c=self.cap
        need(not self.owned and args==(RUN,c.START,c.ISSUE,CONTACT,CAP,TAG,'/usr/bin/python3 -IBS -'))
        need(not any(os.path.lexists(path(s)) for s in (*SUFFIX,'claim','accepted','failure')))
        challenge=json.loads(read(PC/'challenge.json',CHALLENGE))
        x=challenge['exception']
        need(challenge['next_run']==RUN and challenge['package08']==c.PACKAGE)
        need(x['closed']==challenge['closed']==c.ORIG['07'][-1] and x['production_only'] is True)
        need(x['C_exit']==1 and x['C_end']=='UNKNOWN' and x['science07']=='NOT_ACCEPTED' and x['common']=='UNRESOLVED')
        self.event=evidence(self.stem,self.pin)
        token=c.enc(dict(event=self.event,stem=self.stem,bindings=args,wire=WIRE,challenge=CHALLENGE,
                         at_ns=time.time_ns(),release=False))
        # Fixed path for all handback stems and process instances. Never unlock or delete.
        exclusive('claim',token)
        self.owned=True
        self.claim=sha(token)
        read(path('claim'),self.claim)
        return True
    def collect(self,contact):
        try:
            receipt=self.wire.take_once(contact,self)
            need(self.owned and receipt['release'] is False)
            raw=read(path('out'),receipt['sha256']['out'])
            need(json.loads(raw)['arms']==self.event['arms'])
            read(path('claim'),self.claim)
            out=self.cap.enc(dict(claim=self.claim,receipt=receipt,run=RUN,release=False))
            exclusive('accepted',out)
            return sha(out)
        except BaseException as error:
            if self.owned:
                exclusive('failure',self.cap.enc(dict(error=type(error).__name__,at_ns=time.time_ns(),
                    artifacts=[k for k in SUFFIX if os.path.lexists(path(k))],release=False)))
            raise

def main(stem,pin):
    need(sys.flags.isolated and sys.dont_write_bytecode)
    cap=load('capture08',RECV,CAP)
    wire=load('wire08',RECV,WIRE)
    contact=load('contact08',PC,CONTACT)
    print('accepted',Custodian(cap,wire,stem,pin).collect(contact))
if __name__=='__main__':main(*sys.argv[1:])
