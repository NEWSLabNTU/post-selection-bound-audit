"""Read only public administrative documents and pinned local Python source. No imports of candidates."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
import json,re,traceback
D=Path(__file__).resolve().parent
T5=D.parents[1]
TK=T5/'cl_mainline_coord_resume_20261226/takeover'
doc=TK/'DISPATCH_WF142_PARENT_JOIN_PC_20261228.md'
def eq(k,a,b):
    print(k,'observed',repr(a),'expected',repr(b),flush=True)
    if a!=b:raise AssertionError(k)
def get(p,h):
    b=p.read_bytes()
    eq(str(p.relative_to(T5)),sha256(b).hexdigest(),h)
    return b
def pair(name,b,c):
    r=c.decode().splitlines()
    eq(name+' L2',r[1],'draft sha256 after fill: '+sha256(b).hexdigest())
    eq(name+' last',r[-1],'RESULT: PASS')
def main():
    c=get(TK/('CLAIMS_'+doc.stem+'.txt'),'f326f2c03ae306ec6166176e4712b728f5eeaf961d7b3b4e1efb8c87bfa6d021')
    b=get(doc,'19676a421e7bc3483a40d5be5501b23331bc669e9bdc7ddcc52beeee790b44f6')
    pair('job',b,c)
    src={}
    for line in b.decode().splitlines():
        if ' | sha | ' in line:
            i,_,p,h=line.split(' | ')
            src[i]=get(T5/p[3:],h)
    eq('bindings',len(src),22)
    for x,y in ((2591,2592),(2713,2714),(2768,2769),(2770,2771)):
        pair(str(x),src['C'+str(x)],src['C'+str(y)])
    eq('assignment message',json.loads(src['C2700'])['id'],'01a2b85f-e079-75c2-b9b1-13d739ac3384')
    items=[l.split('\t') for l in src['C2772'].decode().splitlines()]
    eq('source slots',len({n for n,_,_ in items}),29)
    for name,source,h in items:
        if not source.startswith('T5\\') or not source.endswith('.py'):raise ValueError('non-source')
        get(T5/source[3:],h)
    for cid,base in (('C2763','three_join.py'),('C2764','join_pc.py'),('C2765','final_join.py')):
        eq(
            'patched group '+base,src[cid]==(D.parent/'pc_join_fault_1226'/base).read_bytes(),True)
    eq('group order',b'prior=lib.flow.complete' in src['C2764'] and b'extra=lib.final.after_primary' in src['C2764'],True)
    eq('three separate bindings', '成组使用' in src['C2713'].decode(),True)
    line=src['C2003'].decode().splitlines()[23]
    print('FOUR_ROLES L24',line)
    for phrase in ('未在已核汇总中确认该列','不能用不换首选的原赢家贡献代替限制后重新择优'):
        eq('B4 '+phrase,phrase in line,True)
    def source(cid):
        hit,=[s for s in src['C2003'].decode().splitlines() if s.startswith(cid+' | sha | ')]
        _,_,path,h=hit.split(' | ')
        return get(T5/path[3:],h).decode().splitlines()
    b4=source('C11')[54]
    print('plan L55',b4)
    eq('B4 defined','B4 模态切换' in b4 and '同模态上界' in b4,True)
    # Only publicly reported workload denominators, never a data file.
    row=source('C28')[9]
    z=re.search(r'每颗 ([\d,]+) 窗、([\d,]+) 个动作',row)
    eq('public size fields',z is not None,True)
    n,a=(int(v.replace(',','')) for v in z.groups())
    sizes={'traces':3*a*6*30*2*4,'probability':3*a*6*4,'top':3*a*2,
           'metric':3*a*3*8,'target':n*30*2*8,'mask_if_bool':n*30}
    print('formal logical bytes conditional on full valid capture',sizes)
    print('sum of listed payloads B',sum(sizes.values()),'conditional float32 predictions, int16 top and float64 metrics')
    print('upper bound for extra R gathers B',3*a*30*2*4,'without indexing scratch')
    print('PASS PC sources only / no calculation on study inputs')
if __name__=='__main__':
    (D/'records').mkdir()
    with (D/'records/sources.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
