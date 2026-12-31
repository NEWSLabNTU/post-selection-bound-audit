from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[5]
F=X/'q13r'
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_31F_r2.md'
R=A/'CLAIMS_ND_RUN_31F_r2.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'856985be966f2141d7c0900124c80c66aa2814b4e9d04df1bafc00c70bd7c032')
    ack=get(R,'054c3f9c018da8d879ca9f88c44368c831e79872e48d71a6185e788c4cd5cb3a')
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
    need(len(pins)==80)
    print('public pair PASS, bound files observed',len(pins),'expected 80 (72 local, 8 controller receipt)')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(F/'pack13.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==F/'dispatch13.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798705800)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(9701,9702),(9710,9711),(9750,9751),(9752,9753),(9754,9755),(8230,8231),(8141,8142),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C9703']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    proof=get(*pins['C9752']).decode('utf-8-sig').splitlines()
    for n,k in [(9970,'C9750'),(9971,'C9751'),(9708,'C9708'),(9703,'C9703'),*enumerate(p.PUBLIC_REFS,9972),(9704,'C9704'),(9705,'C9155'),(9718,'C8246'),(9977,'C8244'),(9979,'C9760'),(9980,'C9761'),(9709,'C9709'),(9706,'C9706'),(9707,'C9707')]:
        row,=[v.split(' | ') for v in proof if v.startswith('C'+str(n)+' | ')]
        need(row[3]==pins[k][1] and T/row[2][3:]==pins[k][0])
    need('P12_ND_29Q13_E31F' in proof[5])
    need(pins['C9705']==pins['C9155'] and pins['C9155'][0]==F/'issue_13.py')
    need(pins['C9707'][1]==p.bridge().ISSUE30 and pins['C9707'][0].name=='nd_issue_31a.py')
    need(pins['C9708'][1]=='b709c5c5ef54beeeaf8a1e6279408b1550464041df09bef4439249fd15c32336')
    need(pins['C9756'][1]=='90393f82978f3d4874346c7af841d30beb8c45bd94ee105fef4954d804bdc80c')
    need(pins['C9757'][1]=='867c06a57a8fa27293b9c07336b2afea81cd0ee5abf59ea920a8aa12fe68ebdc')
    need(pins['C9750'][1]=='d0d36ed95b6676eda591a7f7bf90e319c2c882fa14a28881d7966b4d2725d590')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798687931','1798705800'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__)
        sys.exit(1)
