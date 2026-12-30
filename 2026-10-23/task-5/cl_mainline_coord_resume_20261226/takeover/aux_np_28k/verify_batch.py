"""Only 28K scheduling. Independent literal fixtures, no producer execution."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'aux_np_28j_occupancy'))
from schedule import prepare,compare_order

num=0
def check(label, want, got):
    global num
    num+=1
    print(num,label,'expected',want,'observed',got,flush=True)
    if got!=want:
        raise AssertionError(label)

def reject(label,reason,fn,*args,**kwargs):
    try:
        fn(*args,**kwargs)
    except ValueError as e:
        check(label,reason,str(e))
    else:
        check(label,reason,'accepted')

# Global UTF-8 order a, b, é. Original file order é, a, b. Selection b, é.
z=dict(window_id='third',scenario_id='é',roster=[81]+list(range(31)),outside=[39])
a=dict(window_id='first',scenario_id='a',roster=[70],outside=[])
b=dict(window_id='second',scenario_id='b',roster=[17,42],outside=[])
rows=[z,a,b]
choose=[' second ','','third']
text='N1b:1,N1:3.0'
def curves(**changes):
    params=dict(seed=20261006,stage='W19',arms=text,index_rows=rows,windows=choose,rotate=True)
    return prepare(**dict(params,**changes))

c=curves()
check('short names and global streams',
      [('second',0,'N1b_1',0,0,(20261117,3,2,1)),
       ('second',0,'N1_3',0,0,(20261117,1,3,1)),
       ('third',1,'N1_3',31,31,(20261117,1,3,2)),
       ('third',1,'N1b_1',31,31,(20261117,3,2,2))],list(c.steps))
check('count fields',{'N1b_1':{'rows':31,'landed_rows':31},
                      'N1_3':{'rows':31,'landed_rows':31}},c.arms)
check('subset', (3,2,False),(c.index_size,c.windows,c.full_dimensions))
check('unselected row changes stream',0,curves(index_rows=[z,dict(a,scenario_id='zz'),b]).steps[0].stream_id[3])
check('order from source',['third','first','second'],
      [s.window_id for s in curves(arms='N1:0.3',windows=None).steps])
for seed in (20261006,20261007,20261008):
    solo=curves(seed=seed,arms='N1b:1.0')
    check('one arm independent '+str(seed),(seed,['N1b_1'],(20261117,3,2,2)),
          (solo.seed,list(solo.arms),solo.steps[-1].stream_id))
for key,value,reason in [
    ('seed',20261009,'seed'),('arms','N1:1,N1:1.0','duplicate arm'),
    ('arms','N1b:0','amplitude'),('arms','N1:0.1,N1:1','stage'),
    ('stage','W17','stage'),('windows',[],'selection'),
    ('windows',['third','third'],'selection'),('windows',['third','q'],'unknown window'),
    ('index_rows',[z,dict(a,scenario_id='b'),b],'scenario identity'),
    ('index_rows',[z,dict(a,window_id='second'),b],'window identity')]:
    reject('input '+key,reason,curves,**{key:value})

def tick(w,pos,name,n):
    return dict(window_id=w,position=pos,arm=name,forwards=n)

ticks=[tick('second',0,'N1b_1',0),tick('second',0,'N1_3',0),dict(arm='window_setup'),
       tick('third',1,'N1_3',31),tick('third',1,'N1b_1',31)]
plain=ticks[:3]+ticks[3:][::-1]
check('rotation',4,compare_order(c,ticks))
check('no rotation',4,compare_order(curves(rotate=False),plain))
reject('order mismatch','1/N1_3/arm',compare_order,c,plain)
reject('missing','missing step',compare_order,c,ticks[:-1])
reject('extra','extra step',compare_order,c,ticks+[ticks[0]])
for k,v in [('window_id','other'),('position',2),('forwards',True),('arm','N2_0.1')]:
    reject('wrong '+k,'1/N1b_1/'+k,compare_order,c,ticks[:-1]+[dict(ticks[-1],**{k:v})])

# One-shot N2 iterators: no replay for second amplitude. No action inputs for unselected windows.
ab=[('S0',[17,42],None,None),('D:1',[17],42,None),('O:1',[17,42],42,42)]
aa=[('S0',[70],None,None)]
small='N2:0.01,N1:0.1,N2:0.1,N1b:0.1'
def small_plan(actions):
    return prepare(20261008,'W17',small,rows,windows=['first','second'],rotate=True,actions=actions)

s=small_plan({'first':iter(aa),'second':iter(ab)})
check('small rotated order',['N1_0.1','N2_0.1','N1b_0.1','N2_0.01'],[item.arm for item in s.steps[4:]])
check('small counts',{'N2_0.01':dict(rows=3,landed_rows=1),'N2_0.1':dict(rows=3,landed_rows=1),
                      'N1_0.1':dict(rows=0,landed_rows=0),'N1b_0.1':dict(rows=0,landed_rows=0)},s.arms)
check('N2 seed sharing',[(20261117,2,1,1),(20261117,2,0,1)],[s.steps[5].stream_id,s.steps[7].stream_id])
reject('no source for second','source actions',small_plan,{'first':aa})
check('positive standalone',31,prepare(20261007,'W17','N1:0.1',rows,windows=['third']).steps[0].forwards)
print('FINISHED new schedule observations',num)
