from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'c'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_30L.md'
R=A/'CLAIMS_ND_RUN_30L.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'60cfff6e2b0e427c6982e265e098ffbd7db9ffd8e386a00d8331ef4b72ead9d1')
    ack=get(R,'1fd6b783369244667319fa90ebc51bdecd31a9f45673387f10ab380fb050f76a')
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
    need(len(pins)==93)
    print('public pair PASS, bound files observed',len(pins),'expected 93')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(F/'pack10.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==F/'dispatch10.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798619400)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(8976,8977),(8842,8843),(8554,8548),(8230,8231),(8141,8142),(8304,8305),(8254,8255),(8168,8169),(8279,8280),(8556,8557),(8579,8580),(8572,8573),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C8957']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    proof=get(*pins['C8842']).decode('utf-8-sig').splitlines()
    for n,k in enumerate(('C8957',*p.PUBLIC_REFS),9811):
        row,=[v.split(' | ') for v in proof if v.startswith('C'+str(n)+' | ')]
        need(row[3]==pins[k][1] and T/row[2][3:]==pins[k][0])
    need('P12_ND_29Q10_E30L' in proof[5])
    row,=[v.split(' | ') for v in proof if v.startswith('C9821 | ')]
    need((T/row[2][3:],row[3])==pins['C9155'] and pins['C9155'][0]==F/'issue_l.py')
    need(pins['C8160'][1]==p.bridge().ISSUE30 and pins['C8160'][0].name=='nd_issue_30i.py')
    need(get(*pins['C8574']).decode().splitlines()[-1]=='RESULT: PASS')
    need(get(*pins['C8584']).decode().splitlines()[-1]=='RESULT: PASS')
    need(pins['C8564'][1]=='b2883a1e94d025dc3d544cf9dbda4c531372c15c35909f1aa5c49002ec773af1')
    need(pins['C8594'][1]=='8df3e272ff763cbd1869c1b85b1dd0ac11f74ee67cf02994a8eec6582ab12a34')
    need(pins['C8595'][1]=='6d9a28585d7bb89899e0ebaab7c1edd71be4dd807c677b5a822448e95423d563')
    need(pins['C8556'][1]=='ba134d1f07f98330bf3d739b09aa883acff8ee6dd24e4024a9b919fa662cf941')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798610943','1798619400'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
