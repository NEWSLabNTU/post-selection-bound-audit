from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'e'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_30M_r2.md'
R=A/'CLAIMS_ND_RUN_30M_r2.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'871ba35c1311176342cfd1e5fea80885b088371055c1a546f6ec8e8a82c04aad')
    ack=get(R,'cc7789611b034220d648035e42693a1f8762b492fa9a1795954363e69c20b8e2')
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
    need(len(pins)==86)
    print('public pair PASS, bound files observed',len(pins),'expected 86')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(F/'pack11.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==F/'dispatch11.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798623000)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(8976,8977),(8842,8843),(8267,8268),(8230,8231),(8141,8142),(8304,8305),(8254,8255),(8168,8169),(8279,8280),(8556,8557),(8489,8490),(8572,8573),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C8957']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    need(get(*pins['C8554']).decode().splitlines()[-1]=='RESULT: PASS' and get(*pins['C8548']).decode().splitlines()[-1]=='LOCAL_DIAG_COMPLETE')
    proof=get(*pins['C8842']).decode('utf-8-sig').splitlines()
    for n,k in enumerate(('C8957',*p.PUBLIC_REFS),9913):
        row,=[v.split(' | ') for v in proof if v.startswith('C'+str(n)+' | ')]
        need(row[3]==pins[k][1] and T/row[2][3:]==pins[k][0])
    need('P12_ND_29Q11_E30M' in proof[5])
    row,=[v.split(' | ') for v in proof if v.startswith('C9923 | ')]
    need((T/row[2][3:],row[3])==pins['C9155'] and pins['C9155'][0]==F/'issue_m.py')
    need(pins['C8160'][1]==p.bridge().ISSUE30 and pins['C8160'][0].name=='nd_issue_30i.py')
    need(get(*pins['C8574']).decode().splitlines()[-1]=='RESULT: PASS')
    need(get(*pins['C8584']).decode().splitlines()[-1]=='RESULT: PASS')
    need(pins['C8564'][1]=='2ac373141a056b1067638ba4fd0150a3562f5c78189535a49fd4c1a53f0027f0')
    need(pins['C8594'][1]=='8b5f32fb5223da55b6c8744525cac56ac0df0041c70515b3a810803a878548ed')
    need(pins['C8595'][1]=='bba524d95f86db4ac5e134483f7026f7f716a1079c34a88cb3c50cf03e064d97')
    need(pins['C8556'][1]=='6dc10de562f9ce848e5c4a64f2e17c304e90b46510e6a47c692f0e3342431b0f')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798613746','1798623000'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
