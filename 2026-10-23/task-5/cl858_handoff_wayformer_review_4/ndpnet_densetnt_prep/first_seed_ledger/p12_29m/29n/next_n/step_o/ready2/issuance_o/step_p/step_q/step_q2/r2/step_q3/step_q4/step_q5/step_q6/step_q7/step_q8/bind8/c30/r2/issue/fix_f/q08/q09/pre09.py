from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'candidate_30J'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_30J.md'
R=A/'CLAIMS_ND_RUN_30J.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'d725fdc2c815bbce48fa59b922e893ce4327c99b712d7c4a8e4e032ce9caf4c4')
    ack=get(R,'cc7be3e96be4906fce8bdc3b508c03e3fb43255b97c87ad016ac5d5db7fdb280')
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[1]=='draft sha256 after fill: '+h(md) and lines[-1]=='RESULT: PASS')
    pins={}
    for line in md.decode('utf-8-sig').splitlines():
        if line.startswith('C') and (' | exec | ' in line or ' | sha | ' in line):
            cid,kind,f,d=line.split(' | ')
            need(cid not in pins and f.startswith('T5\\') and '..' not in Path(f[3:]).parts)
            path=T/f[3:]
            get(path,d)
            pins[cid]=(path,d)
    need(len(pins)==89)
    print('public pair PASS, bound files observed',len(pins),'expected 89')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(F/'pack09.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==F/'dispatch09.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798619400)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(8976,8977),(8842,8843),(8554,8548),(8230,8231),(8141,8142),(8304,8305),(8254,8255),(8168,8169),(8279,8280),(8556,8557),(8579,8580),(8572,8573),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C8957']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    proof=get(*pins['C8842']).decode('utf-8-sig').splitlines()
    for n,k in enumerate(('C8957',*p.PUBLIC_REFS),9510):
        row,=[v.split(' | ') for v in proof if v.startswith('C'+str(n)+' | ')]
        need(row[3]==pins[k][1] and T/row[2][3:]==pins[k][0])
    need('P12_ND_29Q09_E30J' in proof[5])
    need(get(*pins['C8574']).decode().splitlines()[-1]=='RESULT: PASS')
    need(get(*pins['C8584']).decode().splitlines()[-1]=='RESULT: PASS')
    need(pins['C8564'][1]=='dad093104bd8de833fb6ca8fcb8019697b17320be3f9ac7516551f28ae4e7c4d')
    need(pins['C8594'][1]=='1228924f50a9b605538494ab129d4ad3fe6b26d01e6b52b31ed32bb4228b620f')
    need(pins['C8595'][1]=='9cc42dc655addaecbaee4cdd984f7bfa5fcfa115616b6b2a3b613773e81da639')
    need(pins['C8556'][1]=='07303e4b77534dfd5a95673fdd59a47b0b8987d0f991552262552934bfb8f317')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798608376','1798619400'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
