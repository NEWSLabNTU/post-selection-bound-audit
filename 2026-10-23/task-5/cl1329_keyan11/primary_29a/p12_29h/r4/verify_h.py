from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[3]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
import sys,os,subprocess,json
from dataclasses import replace
from fractions import Fraction as Q
from contextlib import contextmanager

@contextmanager
def child(kind):
    with subprocess.Popen([sys.executable,'-B','-X','utf8',str(Path(__file__).resolve()),kind],
                          stdout=subprocess.PIPE,stdin=subprocess.PIPE,text=True) as p:
        try:
            if p.stdout.readline().strip()!='ready':raise RuntimeError('child-start')
            yield
        finally:
            p.stdin.close()
            if p.wait()!=0:raise RuntimeError('child-end')
if len(sys.argv)>1:
    if sys.argv[1]=='leaf':
        print('ready',flush=True)
        sys.stdin.read()
    elif sys.argv[1]=='middle':
        with child('leaf'):
            print('ready',flush=True)
            sys.stdin.read()
    else:raise ValueError('kind')
    raise SystemExit(0)

bindings=[["cl1329_keyan11/mechanism_common_r16_synth_1228/book16.py","6573389437ec286d316ce5df2e8a3ce49a51ce824061fd7fcd9a752bd3532b83"],["cl1329_keyan11/mechanism_common_r16_synth_1228/exact16.py","377fa09904b547267adef780ed995b5c7f1f6d9255f0ad28c56a69139754d0fc"],["cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/student28c.py","e4814ed48b685c015bcdf598c08e0b24fdaded62c9a659d0cc882d6ac23007ca"],["cl1329_keyan11/mechanism_common_r16_synth_1228/student_28c/sample28c.py","19e13011b500fe07774a45f125cb255634926594034ce9306aad220d5c6f2365"],["cl1329_keyan11/primary_29a/p12_bridge.py","d812df3698605c5ef7c4c7a5608c20fa17bd18d719e9d3b45cb536872ad6479d"],["cl1329_keyan11/primary_29a/shared/shared_target.py","1d8c5994041b056cddb6510615a5f78bb9982a71b65b0aa1cf21b98f3edd7361"],["cl1329_keyan11/primary_29a/plane_29d_r2/plane_29d.py","2f4f76959970cb597d562ed1bbd81d7cc24264a9b41786f14723a1235fc28b71"],["cl1329_keyan11/primary_29a/block_29g/blocks_29g.py","f9c50d792304a9665217227d8126ed67efd6071e0ba4f6acaa442eeed80395a4"],["cl1329_keyan11/primary_29a/block_29g/reduce_29g.py","596d5b1865fd1fd83c5e35a414ae0537bba3387e96b1903b413c7aa65f2ad7fa"],["cl1329_keyan11/primary_29a/p12_29h/intake_h.py","6fc0c1417b226d50b2d924c97a7ab8020e61695eae4dc2c803992d355b5a34bf"],["cl1329_keyan11/primary_29a/p12_29h/meter_h.py","d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"],["cl1329_keyan11/primary_29a/p12_29h/paired_h.py","27934c8bd26314aae4f876be5b8cdbdbdd798f7c6da30302f20cf6a6e1c4369b"],["cl1329_keyan11/primary_29a/p12_29h/r4/reduced_h.py","6904fd4f76ad5d0f93dd4dd6e10ae1624941a16e573771655640bc69ea492b3d"],["cl1329_keyan11/primary_29a/p12_29h/r4/entry_h.py","d8e7301d671fb131f8cf878c5a9b182fa3a6c7e97b9df6b7be8186618f24163c"]]
def pins():
    for path,h in bindings:
        read(T/path,h)
pins()
sys.path.insert(0,str(D))
import entry_h as app
import numpy as np
import reduced_h as fake, intake_h as intake, meter_h as meter, paired_h as paired
import blocks_29g as blocks, reduce_29g as reduce
for path,h in bindings:
    p=T/path
    ck('origin '+p.name,Path(sys.modules[p.stem].__file__).resolve(),p)
print('versions',sys.version,np.__version__,meter.psutil.__version__)
ck('legacy modules loaded',sorted(set(sys.modules)&{'deep_02','deep_dt_b_02'}),[])
def reject(k,func,expected):
    try:func()
    except (ValueError,RuntimeError) as e:bad=str(e)
    else:bad='no rejection'
    ck('REJECT '+k,bad,expected)

def change(d,seed,i,**patch):
    tag,rows=d['seeds'][seed]
    updated=rows[:i]+(dict(rows[i],**patch),)+rows[i+1:]
    return dict(d,seeds=d['seeds'][:seed]+((tag,updated),)+d['seeds'][seed+1:])

def good_report(r,labels):
    if set(r['stages'])!=set(labels):return False
    return r['resource_error'] is None and all(s['end']>=s['start'] and s['status']=='ok'
            and s['samples']>=2 and s['seconds']>=0 and s['tree_peak_rss_bytes']>0
            and s['misses']==0 for s in r['stages'].values())

def tree_check(r):
    if r['stages']['total']['max_processes']<3:raise ValueError('tree')

def meter_test():
    m=meter.Meter()
    report={}
    with child('middle'):
        with m.measure(report):
            with m.stage('read'):m.sample()
    print('TREE',json.dumps(report,sort_keys=True))
    ck('tree resources',good_report(report,('read','total')),True)
    tree_check(report)
    ck('tree observed parent + child + grandchild',report['seen_processes']>=3,True)
    changed=dict(report,stages=dict(report['stages'],total=dict(report['stages']['total'],max_processes=1)))
    reject('root only',lambda:tree_check(changed),'tree')
    class Missing:
        def children(self,recursive):raise meter.psutil.NoSuchProcess(0)
    bad={}
    def miss():
        m=meter.Meter()
        m.root=Missing()
        with m.measure(bad):
            with m.stage('read'):pass
    reject('synthetic unavailable process',miss,'resource-NoSuchProcess')
    ck('resource gap retained',(bad['resource_error'],bad['stages']['total']['status'],
       bad['stages']['read']['tree_peak_rss_bytes']),('NoSuchProcess','failed',None))

def test_read():
    ab=fake.read()
    wf=fake.read('Wayformer')
    for data,first,n in [(ab,(102,500),2),(wf,(101,500),31)]:
        cell=intake.project(data)
        ck('ordered live '+cell.name,cell.live,tuple(range(8)))
        ck('first physical '+cell.name,cell.records[0][2].actions[0],first)
        for j in range(3):
            r=cell.records[j][2]
            ck('positions '+cell.name+str(j),r.positions,tuple(range(1+n,1+2*n)))
            ck('mm '+cell.name+str(j),(r.native[0,0],r.delta[0,0,1],r.delta[0,29,1]),
               (1000+125*j,500+125*j,-500-125*j))
    v=wf['seeds'][0][1][1]['actions']
    reject('WF swapped order',lambda:intake.project(change(wf,0,1,actions=v[:-2]+v[-2:][::-1])),'wf-order')
    reject('wrong fold',lambda:intake.project(change(ab,1,0,fold=1)),'fold-pair')
    reject('shape',lambda:intake.project(change(ab,0,0,top_m=np.zeros((5,29,2)))),'top-m')
    reject('wrong key',lambda:intake.project(change(ab,2,1,key='synthetic-z')),'order')
    bad={}
    reject('extra field',lambda:app.run(lambda:change(ab,0,0,old_error=0),fake.generate,fake.train,'both',bad),'columns')
    ck('failed stage trace',([x for x in bad['stages']],bad['failure_class'],
        bad['stages']['read']['status'],bool(bad['stages']['total']['end'])),(['total','read'],'ValueError','failed',True))
    print('EXPECTED FAILURE RECORD',json.dumps(bad,sort_keys=True))

def controls(cell,rows,draws,ids):
    # Pair the actual off/low block with its actual sampled mass. No synthetic
    # failure injected into the 2,000 original receipts or their reported counts.
    layout=blocks.prepare(rows)
    i=next(k for k,b in enumerate(layout.blocks) if b.key==(0,'low','off'))
    f=layout.blocks[i]
    j=next(k for k,d in enumerate(draws) if d.parts[i].mass and d.parts[i].mass<d.denominator//3)
    cnt=tuple(list(ids[j]).count(x) for x in range(8))
    b2,b3,local=f.draw(cnt)
    two,three=reduce.execute(b2,False),reduce.execute(b3,True)
    part=draws[j].parts[i]
    lost=replace(two,proof=None)
    w=part.point_weights
    restored=reduce.consume(f,cnt,lost,three,w)
    ck('isolated inherited',(restored.own,restored.inherited,restored.third,restored.missing),(0,625,625,(2,)))
    no=reduce.consume(f,cnt,lost,replace(three,proof=None),w)
    ck('isolated V debit',(no.contribution(2),no.contribution(3),no.missing),(-375*sum(local),-375*sum(local),(2,3)))
    def patched(p):return replace(draws[j],parts=draws[j].parts[:i]+(p,)+draws[j].parts[i+1:])
    z=reduce.summarize((patched(restored),patched(no)))
    ck('isolated counts',tuple(z[k] for k in ('draws','inherited','missing_blocks','missing_steps','missing_draw','over_draw')),
       (2,1,2,3,2,2))
    reject('false proof',lambda:reduce.consume(f,cnt,lost,replace(three,proof=replace(three.proof,lower=Q(626))),w),'certificate')
    def keep(p):
        if p.contribution(2)!=-375*sum(local):raise ValueError('debit')
    reject('forgot V',lambda:keep(replace(no,v=0)),'debit')
    print('CONTROL draw index',j,'block mass',sum(local),'denominator',draws[j].denominator)

def validate(result):
    cell,bank,rows,links,trace,errors,metrics,ids,out=result
    point,pv,draws,left,stats,brackets=out
    ck('shape',(len(cell.keys),len(cell.live),len(rows),len(links),len(trace),ids.shape),(9,8,24,3,15,(2000,9)))
    ck('same target',all(w.target is bank[k][2] and not w.target.flags.writeable and
        np.array_equal(w.target,w.u) and not w.cal.any() for group in links for k,w in enumerate(group)),True)
    clone=replace(links[2][0],target=links[2][0].target.copy())
    reject('private clone',lambda:app.bind(cell,bank,rows,links[:2]+((clone,)+links[2][1:],)),'target')
    reject('winner before gate',lambda:app.bind(cell,bank,(replace(rows[0],pick=-1),)+rows[1:],links),'winner')
    ck('split count',sum(len(t[4]) for t in trace),75)
    ck('all selections',all((len(a),len(b),len(c))==(4,4,2) and pick==(10,0.,10,-800.,0.)
            for _,_,(a,b,c),pick,_ in trace),True)
    ck('fit fold exclusion',all(len(t['losses'])==15 and t['valid']==min(set(range(5))-{a,f}) and
        set(t['inner'])==set(range(5))-{a,f,t['valid']} and set(t['refit'])==set(range(5))-{a,f}
        for seed,a,_,_,log in trace for f,t in enumerate(log)),True)
    ck('fresh executed',all((r.pick,r.cg,r.nh,r.s_on)==(0,i%4<2,4<=i<6,i%4>=2)
             for i,r in enumerate(rows[:8])),True)
    ck('error by scene',np.array_equal(errors[:,:,:2],np.tile([[0.,0.],[0.,0.],[625.,375.],[625.,375.]],(3,2,1))),True)
    ck('student finite',np.isfinite(errors).all() and np.any(errors[:,:,5]>0),True)
    for name,start in [('low',0),('high',4)]:
        z=errors[:,start:start+4].reshape(-1,6).sum(0)/12
        oracle=np.array([1-z[5]/z[4],(z[0]-z[2])/((0+0+250+250)/4),z[2]-z[1],z[3]-z[1]])
        ck(name+' combined from raw terms',np.allclose(oracle,metrics[name][-1],rtol=0,atol=1.e-10),True)
    print('SYNTH groups',metrics)
    gold=np.random.default_rng(20261115).integers(0,9,2000*9).reshape(-1,9)
    ck('all raw indices identical',np.array_equal(ids,gold),True)
    print('SYNTH indices sha256',hashlib.sha256(ids.astype('<i8').tobytes()).hexdigest())
    reject('drop one',lambda:paired.schedule_ok(ids[:-1],9),'draw-axis')
    ck('point',pv,(125,125,125,0,125,125,0))
    ck('defined draws',(len(draws),stats['undefined'],stats['missing_draw']),(2000,0,0))
    expected=[];empty=via=inv=alt=zeros=0
    for j,row in enumerate(gold):
        drawn=[int(k) for k in row if k!=8]
        denom=len(drawn)
        v=Q(250*sum(x in (2,3,6,7) for x in drawn),denom)
        expected.append((v,v,v,0,v,v,0))
        if draws[j].denominator!=3*denom or left[j]!=expected[-1]:
            ck('draw '+str(j),(draws[j].denominator,left[j]),(3*denom,expected[-1]))
        used=[any(k in (b,b+1) for k in drawn) for b in (0,2,4,6)]
        empty+=3*used.count(False)
        via+=int(used[2]); inv+=6*used[0];alt+=6*used[2];zeros+=6*(int(used[1])+int(used[3]))
    ck('all 2000 x 7 lower and cuts',left==expected,True)
    ck('point and variable denominators',(point.denominator,len(set(d.denominator for d in draws))>1),(24,True))
    ck('empty carry',all(p.point_weights==orig.point_weights and p.contribution(2)==p.contribution(3)==0
       for d in draws for p,orig in zip(d.parts,point.parts) if p.mass==0),True)
    ck('empty and route2',(stats['empty'],stats['route2_draw']),(empty,via))
    ck('route counts',stats['routes'],dict(inverse=inv,orthogonal=alt,**{'zero-columns':zeros}))
    print('SYNTH stats',stats)
    for j,k in enumerate(paired.METRICS):
        lo,up,count,ix,n=brackets[k]
        values=[x[j] for x in expected]
        linear=sorted(values)
        ref=linear[49]+(linear[50]-linear[49])*Q(39,40)
        ck('bounds '+k,(lo,count,n,up>=ref,up-ref<=Q(1,1000)),(ref,sum(x>0 for x in values),61,True,True))
        ck('profiles '+k,ix==tuple(sorted(range(2000),key=lambda i:(values[i],i))[:60]),True)
        print('SYNTH endpoints',k,float(lo),float(up))
    def paired_ok(candidate):
        if not np.array_equal(candidate,gold):raise ValueError('schedule')
    mismatch=ids.copy();mismatch[0,0]=(mismatch[0,0]+1)%9
    reject('index mismatch',lambda:paired_ok(mismatch),'schedule')
    controls(cell,rows,draws,ids)

meter_test()
test_read()
report={}
print('START reduced job',meter.utc(),flush=True)
try:
    result=app.reduced(report)
finally:
    print('STAGES',json.dumps(report,sort_keys=True,allow_nan=False),flush=True)
ck('actual phases',good_report(report,('total','read','generate','refit','resample')),True)
validate(result)
pins()
print('RESULT: PASS')
