from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'v12'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_31A.md'
R=A/'CLAIMS_ND_RUN_31A.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'ee3e3ae8a4ce6bb0d12648dae6da0bea05c638f4fbdd19706707f04338998869')
    ack=get(R,'e5df03b8aaf2512290a86348edce180b0853f059a82604ca89d35f2211491c0b')
    lines=ack.decode('utf-8-sig').splitlines()
    need(lines[1]=='draft sha256 after fill: '+h(md) and lines[-1]=='RESULT: PASS')
    pins={}
    for line in md.decode('utf-8-sig').splitlines():
        if line.startswith('C') and (' | exec | ' in line or ' | sha | ' in line):
            cid,kind,f,d=line.split(' | ')
            need(cid not in pins and f.startswith('T5\\') and '..' not in Path(f[3:]).parts)
            path=T/f[3:]
            if cid in {f'C{i}' for i in range(9765,9773)}:
                need(lines.count(f'{cid} {kind} {path} expected {d} | observed {d} | MATCH')==1)
            else:get(path,d)
            pins[cid]=(path,d)
    need(len(pins)==71)
    print('public pair PASS, bound files observed',len(pins),'expected 71 (63 local, 8 controller receipt)')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(F/'pack12.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==F/'dispatch12.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798677000)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(9701,9702),(9710,9711),(9750,9751),(9752,9753),(9754,9755),(8230,8231),(8141,8142),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C9703']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    proof=get(*pins['C9752']).decode('utf-8-sig').splitlines()
    for n,k in [(9940,'C9750'),(9941,'C9751'),(9942,'C9708'),(9943,'C9703'),*enumerate(p.PUBLIC_REFS,9944),(9949,'C9704'),(9950,'C9155'),(9951,'C8246'),(9952,'C8244'),(9953,'C9760'),(9954,'C9761'),(9962,'C9709'),(9964,'C9706'),(9965,'C9707')]:
        row,=[v.split(' | ') for v in proof if v.startswith('C'+str(n)+' | ')]
        need(row[3]==pins[k][1] and T/row[2][3:]==pins[k][0])
    need('P12_ND_29Q12_E31A' in proof[5])
    need(pins['C9705']==pins['C9155'] and pins['C9155'][0]==F/'issue_12.py')
    need(pins['C9707'][1]==p.bridge().ISSUE30 and pins['C9707'][0].name=='nd_issue_31a.py')
    need(pins['C9708'][1]=='6f8a42775ca0f086bdb3d863c81f71940fb3d41f4e402bf5ef4e47d63fa04555')
    need(pins['C9756'][1]=='523c0bd1551e0d7560daf9963575b32ce621e0a93083f6b45df3daa3101dcd45')
    need(pins['C9757'][1]=='d2f483dc421fbc56ccf6255c070bdce3cdecca695b5e4747cdb6125fcfad5f1a')
    need(pins['C9750'][1]=='13e20a6cb1381a961e885d07c2d33b9fea2d9b8d303d14f262955aae8336ace6')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798658770','1798677000'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
