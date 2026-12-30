from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[4]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_30I.md'
R=A/'CLAIMS_ND_RUN_30I.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f')
    ack=get(R,'b83811c92c56992eefcfe92eaf4dc9e88924c4e3baeca2f10a3f9896eda58cbe')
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
    need(len(pins)==81)
    print('public pair PASS, bound files observed',len(pins),'expected 81')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(X/'pack08i.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==X/'dispatch08i.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798619400)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(8842,8843),(8554,8548),(8230,8231),(8141,8142),(8304,8305),(8254,8255),(8168,8169),(8279,8280),(8556,8557),(8579,8580),(8572,8573),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C8584']).decode().splitlines()==[pins[k][0].name+' '+pins[k][1] for k in p.PUBLIC_REFS])
    proof=get(pins['C8842'][0].parent/'records/confirm08.txt','2e7086358ae2e1ebc299479eb62fc557baf49ea444fcc22b3f7bebacde8629b9').decode().splitlines()
    need(proof[-3]=='RESULT: PASS' and proof[-1]=='exit observed 0 expected 0')
    need([x.split()[3] for x in proof if x.startswith('command ') and ' identical ' in x]==[pins[k][0].name for k in p.PUBLIC_REFS])
    need(pins['C8564'][1]=='eb476cceaef3e07bef3e3fa29eda1f454899d83b0859f3800db949c15d036db7')
    need(pins['C8594'][1]=='499f02a532ff492daea6bd606a4e1ab50e22812ffab5a2a35d585669a922463c')
    need(pins['C8595'][1]=='4c8940508ce7c9cd6696b13cf17a6599ac9e53e1aac6a0702b0f1fdc6ae5e8bb')
    need(pins['C8556'][1]=='447881f1dd767bb298a995515c642c9f3f3d4e50272307022b53295f9c8f9bdf')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798605573','1798619400'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
