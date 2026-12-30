from pathlib import Path
from hashlib import sha256
import sys,time,types,traceback
X=Path(__file__).resolve().parent
W=X.parents[3]
T=W.parents[19]
A=T/'cl_mainline_coord_resume_20261226/takeover'
O=A/'ND_RUN_30H.md'
R=A/'CLAIMS_ND_RUN_30H.txt'
def need(ok):
    if not ok:raise ValueError('hold')
def h(b):return sha256(b).hexdigest()
def get(f,d):
    need(f.is_file() and f.resolve(strict=True)==f)
    b=f.read_bytes()
    need(h(b)==d)
    return b
def pre():
    md=get(O,'fcaa3fc340d36114ae967cecf4217eccd2f36def397b3a7fda63a6ecb9cc5df1')
    ack=get(R,'0573a43b804192e118d5a7c6364a123f7526db88382ba3ed42a4a136f7c120a3')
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
    need(len(pins)==71)
    print('public pair PASS, bound files observed',len(pins),'expected 71')
    for s in get(*pins['C7013']).decode('utf-8-sig').splitlines():
        skill,d=s.split()
        need(skill in ('research-core','research-analysis'))
        get(Path.home()/'.codex/skills'/skill/'SKILL.md',d)
    p=types.ModuleType('bound')
    p.__file__=str(W/'pack07h.py')
    need(pins['C8235'][0]==Path(p.__file__) and pins['C8236'][0]==W/'dispatch07h.ps1')
    exec(compile(get(*pins['C8235']),p.__file__,'exec',dont_inherit=True),vars(p))
    locked=dict(entry=pins['C8236'][1],binder=pins['C8235'][1],main=p.MAIN,inventory=p.MAP,join=p.JOIN)
    need(p.order(md,ack,int(time.time()),locked)==1798619400)
    need(all(pins[k][1]==v for k,v in zip(p.PUBLIC_REFS,locked.values())))
    for i,j in [(8230,8231),(8141,8142),(8304,8305),(8254,8255),(8168,8169),(8279,8280),(8556,8557),(8579,8580),(8572,8573),(7296,7297),(7186,7187)]:
        p.pair(get(*pins['C'+str(i)]),get(*pins['C'+str(j)]))
    need(get(*pins['C8584']).decode().strip().split(' [',1)[0].split(' | ')==list(locked.values()))
    need(pins['C8564'][1]=='3b453a63b62bbda9f775022e67d6987249c17e01dea7246b9ae9b71196ab3344')
    need(pins['C8594'][1]=='c3c2e6df3bf0c54d215eaed0ba7b66353445b8fb92fce79f1d735b5ab2c864b2')
    need(pins['C8595'][1]=='ed7c1900e61deb0e9de201ffd7d9ceef2ca4bc2e2034da082f7957ea0ca906c3')
    need(pins['C8556'][1]=='9fa35504f01a4b782d90d84544bc7284000e9434d69e4f5d8f9805eee32af7ce')
    need(p.cited_fields(md.decode('utf-8-sig').splitlines(),p.PREFIX[0],p.PUBLIC_REFS)[:8]==p.PREFIX+['1798603935','1798619400'])
    print('07, v4, signatures, five pins and current order observed PASS expected PASS')
    return p,md,ack,pins
if __name__=='__main__':
    try:pre()
    except BaseException as e:
        print('STOP',type(e).__name__,[(x.name,x.lineno) for x in traceback.extract_tb(e.__traceback__)])
        sys.exit(1)
