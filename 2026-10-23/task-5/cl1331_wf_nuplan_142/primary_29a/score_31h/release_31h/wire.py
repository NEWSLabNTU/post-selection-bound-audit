"""PC candidate. Only trusted in-memory references; no credentials, I/O or runner.
The original primary, choice, v2 and v1 results are returned without extension.
The caller owns the independent commitments and lifetime of all buffers.
"""
from types import SimpleNamespace as NS
from math import isfinite
import numpy as np

SEEDS=(20261006,20261007,20261008)
class Conflict(RuntimeError):
    """Must escape both optional handlers."""
def require(ok,why):
    if not ok: raise Conflict(why)
def sealed(receipt,verify):
    if receipt is None or receipt is False or verify(receipt) is not True:
        raise PermissionError('primary or scope')
def physical(a):
    return (a['slot'],a['object_id'],a['candidate_id'])
def header(m,w):
    return (m['key'],w['window_id'],m['recording'],m['city'],m['day'],m['vehicle'],m['date'],
            tuple(physical(a) for a in w['actions'][32:]))
def check_order(expected,observed):
    require(expected==observed and len(expected)>0,'ordered common roster')
def check_mask(mask,n):
    require(mask.shape==(n,) and mask.dtype==bool and mask.all(),'common support')
def check_draw(original,current,targets):
    require(original==current,'donor order')
    require(len(current) in (0,20) and targets.shape==(len(current),30,2),'pseudo only')
def check_bundle(B,days,bindings,ref=None):
    sig=B.day.signature(days)
    require(sig in bindings,'day signature')
    try:
        x=B.v2.check_bundle(days,bindings)
        B._check_indices(x)
    except (ValueError,KeyError,TypeError,IndexError,AttributeError) as exc:
        raise Conflict('day identity') from exc
    if ref is not None:
        require(x is ref[0] and x.sha256==ref[1],'foreign day bundle')
    return x,x.sha256

class Donors:
    """One row at a time. Only temporary scalar columns span windows."""
    def __init__(self,F,main):
        self.F,self.main=F,main
        self.current=None
        self.failed_seeds={}
        self.rows={s:[] for s in SEEDS}
        self.entries={s:[] for s in SEEDS}
        self.fault=False
    def connect(self,records):
        # Six already emitted these same calibrated losses. Verify with
        # Cal2.stage's actual AM before any use of the denominator.
        require(len(records)==3*self.main.n,'six count')
        for k,(s,i,key,_,rc,_,arms,why) in enumerate(records):
            require((s,i,key)==(SEEDS[k%3],k//3,self.main.keys[k//3]),'six order')
            a=self.main.packages[s]['private']['S']['acted'][i]
            require(isinstance(a,(bool,np.bool_)) and (not a or len(rc)>0),'gate menu')
            if why is not None or not np.isfinite(rc).all() or not isfinite(arms[0,0]):
                self.fault=True
                return
            self.entries[s].append(NS(acted=bool(a),am=float(arms[0,0]-rc.min()) if a else 0.))
    def drawn(self,s,i,draw):
        if self.fault:return
        require(s in self.rows and s not in self.failed_seeds and i==len(self.rows[s]),'draw row')
        require(self.current is None and len(draw)==20,'draw lifecycle')
        self.current=(s,i,draw,tuple(map(int,draw)))
    def failed(self,s,i,draw,fault):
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
    def window(self,s,i,cm,choices,targets,draw,h):
        if self.fault:return
        require(s in self.rows and s not in self.failed_seeds,'draw row')
        require(i==len(self.rows[s]) and len(choices)==31*self.main.rows[s][i]['L'],'draw row')
        if draw is None:
            require(self.current is None and np.isnan(h),'no pool')
            old,ids=(),()
        else:
            require(self.current is not None and self.current[:2]==(s,i)
                    and self.current[2] is draw,'draw object')
            old,ids=self.current[3],tuple(map(int,draw))
        self.current=None
        check_draw(old,ids,targets)
        gate=self.entries[s][i]
        x=self.F.Draw(self.main.keys[i],gate.acted,cm,choices,ids,targets,
                      float(h) if ids else None,gate.am)
        try:
            with np.errstate(invalid='raise',divide='raise',over='raise'):
                value=self.F.forced_row(x,old)
        except (ArithmeticError,ValueError,IndexError,TypeError,KeyError):
            self.fault=True
            return
        require(ids==tuple(map(int,draw)) if ids else draw is None,'draw changed')
        self.rows[s].append(value)
    def validate_cal2(self,source):
        for s in SEEDS:
            for i,arm in enumerate(self.entries[s]):
                require(arm.acted==(source.choices[s][i]>=0),'S gate')
                require(arm.am==source.x[s]['AM'][i],'AM source')
    def finish(self,meta,B):
        if self.fault or any(len(self.rows[s])!=(0 if s in self.failed_seeds else len(meta)) for s in SEEDS):
            raise ArithmeticError('missing calibrated contribution')
        return self.F.reduced(meta,self.entries,self.rows,B,failed=self.failed_seeds)

class NativeRows:
    """Materialize only the current native Top1 menu, never choose a new winner."""
    def __init__(self,F,rows,s,source,roster):
        self.F,self.rows,self.s,self.source,self.roster=F,rows,s,source,roster
    def __len__(self):return len(self.rows)
    def __getitem__(self,i):
        key,wid,*_,menu=self.roster[i]
        spec=self.source.selected[self.s][i]
        require(spec is not None and spec[:2]==(key,wid),'selected order')
        j,H=spec[2:]
        _,_,windows,losses,gain,baseline,_=self.source.v2_rows
        w=windows[self.s][i]
        require(menu==tuple(physical(a) for a in w['actions'][32:]),'physical menu')
        require((j is None and H==0) or
                (type(j) is int and 0<=j<len(menu) and H>0),'winner or abstention')
        require(baseline[self.s][i]==H==gain[self.s,self.s][i],'v2 self')
        row=self.rows[i]
        require(row['key']==key and w['window_id']==wid and
                losses[self.s][i][:2]==(key,wid),'native order')
        t,_,top=row['predictions_by_seed'][self.s]
        p=t[0,top[0]].astype(np.float64)*1000.
        v=t[np.arange(32,len(t)),top[32:]].astype(np.float64)*1000.
        require(len(menu)==len(v)==len(set(menu)),'physical coverage')
        return self.F.Native(key,wid,p,dict(zip(menu,v)),None if j is None else menu[j],H)

def day_rows(meta,B):
    return B.daily(meta,np.ones(len(meta)),np.ones(len(meta),bool)).rows

class Batch:
    """Single-use adapter for flow.complete. Authentication remains upstream."""
    def __init__(self,lib,roster,verify):
        self.lib,self.roster,self.verify=lib,roster,verify
        self.spent=False
        self.fatal=None
        self.confirmed=False
    def identify(self):
        m,cap=self.main,self.cap
        require(m.complete and m.n==len(self.roster)==len(cap.rows) and
                len(cap.metrics)==3*m.n and tuple(m.packages)==SEEDS,'primary coverage')
        require(self.lib.flow.keys(m.packages)==self.key_sha,'key commitment')
        for s in SEEDS:
            p=m.packages[s]
            check_order(self.roster,tuple(header(r,w) for r,w in zip(p['metadata']['rows'],p['windows'])))
        for i,(entry,row) in enumerate(zip(self.roster,cap.rows)):
            require(entry[0]==row['key']==m.keys[i] and tuple(row['predictions_by_seed'])==SEEDS,
                    'capture order')
            bits=row['mask30']
            reason=row['reason']
            require(bits.shape==(30,) and bits.dtype.kind in 'biu' and
                    ((bits==0)|(bits==1)).all(),'common mask bits')
            complete=bool((bits==1).all())
            require((reason in (None,'nonfinite') if complete else reason=='mask')
                    and row['mask_accepted']==(reason is None),'common mask')
            for k,s in enumerate(SEEDS):
                name,j,key,metrics,why=cap.metrics[3*i+k]
                require((name,j,key)==(s,i,entry[0]) and
                        why==reason==row['system_reasons'][s]==m.issues[s][i] and
                        (row['predictions_by_seed'][s] is None)==(reason is not None)
                        and (reason is None or np.isnan(metrics).all()),'common eligible')
        self.rows=tuple(cap.rows)
        self.meta=m.packages[SEEDS[0]]['metadata']['rows']
        self.days=day_rows(self.meta,self.B)
    def wrap(self,name,op):
        def step(mem):
            # post.attempt catches Exception. Latch fatal failures and prevent any
            # later operation, then propagate beyond that catch at the outer boundary.
            if self.fatal is not None: raise self.fatal
            try:
                require(self.confirmed and mem.primary is self.receipt,'primary reference')
                if name=='donor_support':
                    if not hasattr(mem,'records'):self.tap.fault=True
                    else:self.tap.connect(mem.records)
                out=op(mem)
                if name=='transfer_terms':
                    self.v2=mem.c
                    require(self.v2.v2_rows[0] is self.meta,'v2 roster')
                    check_mask(self.v2.v2_rows[1],len(self.meta))
                if name=='draws':
                    self.bindings=mem.bindings
                    self.ref=check_bundle(self.B,self.days,self.bindings)
                return out
            except (PermissionError,Conflict,self.lib.cal2.IdentityError,self.B.day.IntegrityError) as e:
                self.fatal=e
                raise
            except (ValueError,KeyError,IndexError,TypeError) as e:
                if name in ('donor_support','transfer_terms','draws','cal2_terms','cal4_terms'):
                    self.fatal=Conflict('original binding '+name)
                raise
        return step
    def complete(self,h,*,operations,**old):
        return self.cap.complete(h,operations=tuple((k,self.wrap(k,op)) for k,op in operations),**old)
    def bilateral(self):
        if self.v2 is None or self.cos is None or self.ref is None:
            raise ArithmeticError('missing transfer or groups')
        F=self.lib.final
        _,mask,windows,_,g,_,missing=self.v2.v2_rows
        check_mask(mask,len(self.rows))
        check_bundle(self.B,self.days,self.bindings,self.ref)
        common=[dict(r,window_id=e[1]) for r,e in zip(self.meta,self.roster)]
        native={s:NativeRows(F,self.rows,s,self.v2,self.roster) for s in SEEDS}
        if any(r['target_xy'] is None for r in self.rows):
            raise ArithmeticError('missing required target')
        y=[r['target_xy']*1000. for r in self.rows]
        pairs={}
        for s,t in F.PAIRS:
            if missing[s] or missing[t] or (s,t) not in self.cos.frozen_groups:
                pairs[s,t]=None
                continue
            groups=self.cos.frozen_groups[s,t]
            require(set(groups)=={'fixed','equal_count'} and
                    all(len(a)==len(self.rows) for a in groups.values()),'original groups')
            pairs[s,t]=(native[s],native[t],y,g[s,t],g[t,s],groups)
        try:
            return F.bilateral(common,pairs,self.B,self.bindings)
        except (KeyError,IndexError,TypeError,self.B.day.IntegrityError) as e:
            raise Conflict('bilateral source') from e
        except ValueError as e:
            if str(e) in ('physical support','winner','ordered key','legal menu size',
                          'abstention','original winner','original indices absent',
                          'partition versions','partition','unavailable bin','pair length'):
                raise Conflict('bilateral binding') from e
            raise
    def run(self,cap,h,**kw):
        require(not self.spent,'already consumed')
        self.spent=True
        lib=self.lib
        self.cap,self.main,self.B=cap,h.main,lib.bands
        self.key_sha=kw['key_sha']
        self.ref=self.cos=self.v2=None
        self.tap=Donors(lib.final,h.main)
        self.cal_ok=False
        old=kw.pop('commit')
        def commit(result):
            receipt=old(result)
            sealed(receipt,self.verify)
            self.receipt=receipt
            self.identify()
            self.confirmed=True
            return receipt
        def run3(main,keep,core):
            require(self.confirmed and main is self.main,'unconfirmed')
            a,b=lib.three.run(main,keep,core,tap=self.tap)
            require(self.tap.current is None,'draw lifecycle')
            if not self.tap.fault:
                faults={s:b[s]['fault'] for s in SEEDS if b[s]['fault'] is not None}
                require(self.tap.failed_seeds==faults,'calibration handoff')
            return a,b
        class Cal(lib.cal2.Cal2):
            def stage(obj,registered,bands):
                if not self.tap.fault:self.tap.validate_cal2(obj)
                result=super().stage(registered,bands)
                self.cal_ok=True
                return result
        def prepare4(*args):
            self.cos=lib.cosine.prepare(*args)
            return self.cos
        def forced():
            if not self.cal_ok:raise ArithmeticError('missing AM')
            return self.tap.finish(self.meta,self.B)
        try:
            prior=lib.flow.complete(self,h,commit=commit,three=NS(run=run3,support=lib.three.support,
                  COLUMNS=lib.three.COLUMNS,REASONS=lib.three.REASONS),cal2=NS(Cal2=Cal),
                  cosine=NS(capture=lib.cosine.capture,prepare=prepare4),bands=self.B,
                  transfer=lib.transfer,**kw)
            if self.fatal is not None: raise self.fatal
            require(self.confirmed and prior[0][0][0] is self.receipt,'primary chain')
            extra=lib.final.after_primary(self.confirmed,forced,self.bilateral)
            if self.ref is not None:check_bundle(self.B,self.days,self.bindings,self.ref)
            return prior,extra
        finally:
            self.__dict__.clear()
            self.spent=True
