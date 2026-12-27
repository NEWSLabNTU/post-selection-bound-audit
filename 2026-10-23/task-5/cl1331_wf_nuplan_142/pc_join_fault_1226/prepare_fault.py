"""Read the named evidence. Create only new siblings and the exact source diff."""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout,redirect_stderr
from difflib import unified_diff
import traceback

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
TK=ROOT/'cl_mainline_coord_resume_20261226/takeover'
ORDER=TK/'WF_JOIN_PC_ACCEPT_AND_REPAIR_20261226_r2.md'
RECEIPT=TK/('CLAIMS_'+ORDER.stem+'.txt')
def sha(raw):return sha256(raw).hexdigest()
def eq(k,actual,expected):
    print(k,'observed',repr(actual),'expected',repr(expected),flush=True)
    if actual!=expected:raise AssertionError(k)
def take(p,h):
    raw=p.read_bytes()
    eq(str(p.relative_to(ROOT)),sha(raw),h)
    return raw
def receipt(k,b,c):
    lines=c.decode('utf8').splitlines()
    eq(k+' after fill',lines[1],'draft sha256 after fill: '+sha(b))
    eq(k+' final',lines[-1],'RESULT: PASS')
def edit(src,a,b):
    eq('unique '+a.splitlines()[0],src.count(a),1)
    return src.replace(a,b)
def create(name,data):
    with (HERE/name).open('xb') as f:f.write(data)
    take(HERE/name,sha(data))
def main():
    c=take(RECEIPT,'01361794c4091fdc98049e99c3a4096ea48911ad608a8903a382f9bdcf1a93a8')
    d=take(ORDER,'84fa08d62bbd5129d100ff14c627c67cf69ed7ae63c4df6287a1dcd91915538d')
    receipt('r2',d,c)
    inputs={}
    for line in d.decode('utf8').splitlines():
        if ' | sha | ' in line:
            k,_,p,h=line.split(' | ')
            inputs[k]=take(ROOT/p[3:],h)
    eq('r2 source pins',len(inputs),35)
    for k,n in [('C03','C04'),('C80','C81')]:receipt(k,inputs[k],inputs[n])
    pins=inputs['C84'].decode('utf8').splitlines()
    eq('C84',len(pins),29)
    for line in pins:
        name,p,h=line.split('\t')
        take(ROOT/p[3:],h)
    src={k:inputs[k].decode('utf8') for k in ('C86','C89','C90')}
    t=edit(src['C86'],'if observer is not None and getattr(observer,"tap",None) is not None:',
           'if observer is not None and getattr(observer,"tap",None) is not None and observer.fault is None:')
    t=edit(t,'''        except Exception as exc:
            # Do not retain''','''        except (ArithmeticError,ValueError) as exc:
            # Preserve the legacy numerical need() failures inside _calibrated.
            # Binding exceptions (including ValueError subclasses) must escape.
            if isinstance(exc,ValueError) and (type(exc) is not ValueError or
                    exc.args!=('donor input integrity',)):
                raise
            # Do not retain''')
    t=edit(t,'''            self.prime.fill(np.nan)
        if self.fault is None''','''            self.prime.fill(np.nan)
            if self.tap is not None:
                self.tap.failed(self.seed,i,draw,self.fault)
        if self.fault is None''')
    w=edit(src['C90'],'        self.current=None\n        self.rows=',
           '        self.current=None\n        self.failed_seeds={}\n        self.rows=')
    w=edit(w,"        require(self.current is None and len(draw)==20,'draw lifecycle')",
           """        require(s in self.rows and s not in self.failed_seeds and i==len(self.rows[s]),'draw row')
        require(self.current is None and len(draw)==20,'draw lifecycle')""")
    w=edit(w,'    def window(self,s,i,cm,choices,targets,draw,h):',"""    def failed(self,s,i,draw,fault):
        # Fail closed on a displaced handoff, even when calibration failed.
        if self.fault:return
        require(s in self.rows and s not in self.failed_seeds and i==len(self.rows[s]),'draw row')
        if draw is None:
            require(self.current is None,'no pool')
        else:
            require(self.current is not None and self.current[:2]==(s,i)
                    and self.current[2] is draw,'draw object')
            require(self.current[3]==tuple(map(int,draw)),'donor order')
        self.current=None
        self.rows[s].clear()
        self.failed_seeds[s]=fault
    def window(self,s,i,cm,choices,targets,draw,h):""")
    w=edit(w,'        require(i==len(self.rows[s]) and len(choices)',"""        require(s in self.rows and s not in self.failed_seeds,'draw row')
        require(i==len(self.rows[s]) and len(choices)""")
    w=edit(w,"""        if self.fault or any(len(self.rows[s])!=len(meta) for s in SEEDS):
            raise ArithmeticError('missing calibrated contribution')
        return self.F.reduced(meta,self.entries,self.rows,B)""","""        if self.fault or any(len(self.rows[s])!=(0 if s in self.failed_seeds else len(meta)) for s in SEEDS):
            raise ArithmeticError('missing calibrated contribution')
        return self.F.reduced(meta,self.entries,self.rows,B,failed=self.failed_seeds)""")
    w=edit(w,"            if any(b[s]['fault'] is not None for s in SEEDS):self.tap.fault=True",
           """            require(self.tap.current is None,'draw lifecycle')
            if not self.tap.fault:
                faults={s:b[s]['fault'] for s in SEEDS if b[s]['fault'] is not None}
                require(self.tap.failed_seeds==faults,'calibration handoff')""")
    f=edit(src['C89'],'def reduced(meta,entries,rows,bands):','def reduced(meta,entries,rows,bands,*,failed=()):')
    f=edit(f,"    return {**{s:summarize((s,)) for s in SEEDS}, 'shared3':summarize(SEEDS)}",
           """    def available(ss):
        if any(s in failed for s in ss):
            return dict(status='unavailable',reason='upstream calibration failure')
        return summarize(ss)
    return {**{s:available((s,)) for s in SEEDS}, 'shared3':available(SEEDS)}""")
    diff=[]
    for k,name,new in [('C86','three_join.py',t),('C89','final_join.py',f),('C90','join_pc.py',w)]:
        diff.extend(unified_diff(src[k].splitlines(True),new.splitlines(True),
                     fromfile='pc_join_1226/'+name,tofile=HERE.name+'/'+name))
        create(name,new.encode('utf8'))
    create('repair.diff',''.join(diff).encode('utf8'))
    print('PASS source binding and draft production only')
if __name__=='__main__':
    (HERE/'records').mkdir()
    with (HERE/'records/sources.txt').open('x',encoding='utf8') as log,redirect_stdout(log),redirect_stderr(log):
        try:main()
        except Exception:
            traceback.print_exc()
            raise
