"""Local checks of the conversion and argument forwarding only. No old reducers."""
from pathlib import Path
from dataclasses import replace
from copy import deepcopy
import sys,datetime
sys.path.insert(0,str(Path(__file__).resolve().parent))
from intake_q5 import sha,check,read,root,rec,t5,sources


def frozen():
    for i,p,h in sources():
        check('prior '+str(i),sha(p),h)
    for line in read(rec/'freeze.txt').splitlines():
        path,h=line.split()
        check(path,sha(t5/path),h)


print('start',datetime.datetime.now().astimezone().isoformat(),sha(rec/'freeze.txt'))
frozen()
import bridge_q5 as b
from math import pi
events=[]
failures=0
def expect(name,x,want):
    events.append(name)
    check('test '+str(len(events))+' '+name,x,want)
def reject(name,reason,operation):
    global failures
    try:operation()
    except ValueError as e:got=str(e)
    else:got='allowed'
    expect(name,got,reason)
    failures+=1


class Capture:
    def __init__(self):
        self.events=[]
        self.base={}
        self.extra=b'boundary-marker'
    def report(self,*args):
        self.events.append(('report',args))
        return self.base
    def increment(self,*args):
        self.events.append(('increment',args))
        return self.extra
    def check(self,target,proof,**kwargs):
        self.events.append(('check',kwargs))
        return proof,kwargs
    def tags(self):
        return [p[0] for p in self.events]


ordinary=b.link()
dense=b.link(dense=True)
r,h=ordinary.route,ordinary.history
proof=r.Proof(*([True]*7))
names={i:p for i,p,_ in sources()}
for fn,num in ((ordinary._backend.report,18),(ordinary._backend.increment,19),
               (ordinary._backend.check,26),(dense.native.Slice,22)):
    expect('actual endpoint '+fn.__name__,Path(sys.modules[fn.__module__].__file__).resolve(),names[num].resolve())
expect('same types',ordinary.history is dense.history and ordinary.route is dense.route,True)
old={f.__code__ for f in (ordinary._backend.report,ordinary._backend.increment,ordinary._backend.check,
                           dense.native.connect,dense.native.port.adapt,h.rows,h.measures,h.eligibility)}
old_calls=[]
def trace(frame,event,arg):
    if event=='call' and frame.f_code in old:old_calls.append(frame.f_code.co_name)


def six():
    cells=(('WOMD','AutoBot'),('WOMD','NDPNet'),('WOMD','Wayformer'),
           ('nuPlan_dev','AutoBot'),('nuPlan_dev','Wayformer'),('nuPlan_dev','MTR'))
    for domain,model in cells:
        dev=domain=='nuPlan_dev'
        view='@dev' if dev else ('F0-29' if model=='NDPNet' else 'F0')
        s=r.Scope(domain,model,'@Q5',view,'@order','@pool')
        key='test-key'
        extra=('rec','day') if dev else ()
        refs=(h.Ref(key,'ego',('first','second'),*extra),)
        c=h.Contract(domain,model,.1,21,refs)
        w=h.Window(key,'ego',tuple((j-20)/10 for j in range(21)),(None,)*20+((0.,0.,None),),
                   None,tuple((a,(None,)*20+((x,0.),)) for a,x in [('first',1.),('second',2.)]))
        m=h.Menu(key,domain,model,2,('first','second'),(),())
        triple=(c,(w,),(m,))
        receiver=Capture()
        api=replace(ordinary,_backend=receiver)
        _,forward=api.summarize(s,s,proof,replace(c),triple)
        expect(domain+' '+model+' forwarding',receiver.tags(),['report','increment','check'])
        expect('preserve exact three objects',all(x is y for j in (0,1)
               for x,y in zip(triple,receiver.events[j][1][:3])),True)
        expect('single base and output',receiver.events[1][1][3] is receiver.base and
               forward['base'] is receiver.base and forward['increment'] is receiver.extra,True)
        expect('speed missing and explicit empty menu',(w.anchor_mps,m.legal),(None,()))
        reject('foreign original order','original-order',
               lambda:api.summarize(s,s,proof,c,(c,(replace(w,key='other'),),(m,))))
        reject('foreign pool declaration','source-scope',
               lambda:api.summarize(s,replace(s,pool='@other'),proof,c,triple))
        if dev:
            bad=replace(c,ordered=(replace(refs[0],vehicle_day=None),))
            reject('missing vehicle day','coverage-links',lambda:api.summarize(s,s,proof,bad,(bad,(w,),(m,))))
        else:
            reject('pool order','pool-order',
                   lambda:api.summarize(s,s,proof,c,(c,(replace(w,others=w.others[::-1]),),(m,))))
        expect('negative inputs never requested a reduction',receiver.tags(),['report','increment','check'])
        if (domain,model)!=('WOMD','AutoBot'):continue
        d_only=[]
        full=[]
        for (src,path),(key_name,definition,needs) in r.catalog(s).items():
            if src=='A32':continue
            o=r.Offer(s,src,path,definition,'@prior',True,proof)
            full.append(o)
            if src=='28D01':d_only.append(o)
        receiver.events.clear()
        api.summarize(s,s,proof,c,triple,offers=tuple(full))
        expect('covered by receipt descriptors',receiver.tags(),['check'])
        receiver.events.clear()
        reject('no rebuilding from descriptors','intact-base',
               lambda:api.summarize(s,s,proof,c,triple,offers=tuple(d_only)))
        expect('no calls on missing base',receiver.tags(),[])
        supplied={}
        _,fwd=api.summarize(s,s,proof,c,triple,offers=tuple(d_only),base=supplied)
        expect('counts only, intact supplied base',(receiver.tags(),receiver.events[0][1][3] is supplied),
               (['increment','check'],True))
        receiver.events.clear()
        _,fwd=api.summarize(s,s,proof,c,triple,base=supplied,increment=b'already-bound')
        expect('no repeat of supplied pair',(receiver.tags(),fwd['base'] is supplied,fwd['increment']),
               (['check'],True,b'already-bound'))
        receiver.events.clear()
        effective,_=api.summarize(s,s,proof,c,(c,(w,),(replace(m,legal=None),)))
        expect('unknown preserves source and withholds complete status',(proof.legal_basis,effective.legal_basis),(True,False))
        reject('no history proof','unproven-source',lambda:api.summarize(s,s,replace(proof,history_only=False),c,triple))
        reject('no claimed R source','unbound-menu',lambda:api.summarize(s,s,replace(proof,legal_basis=False),c,triple))
    mt=r.Scope('WOMD','MTR','@Q5','F0','@order','@pool')
    reject('existing MTR stays separate','existing-mtr-port',lambda:ordinary.summarize(mt,mt,proof))


def trial_b():
    api=dense.native
    s=r.Scope('WOMD','DenseTNT','@B','F0-29','@order','@K31')
    pose=(10.,20.,.2)
    layout=(('a',12,(100,101),()),('z',4,tuple(range(200,232)),(245,)))
    # Native and alphabetical order a,z. Independent evaluation order z,a.
    contract=h.Contract('WOMD','DenseTNT',.1,21,(
        h.Ref('z','egoZ',tuple('n'+str(k) for k in range(1,33))),
        h.Ref('a','egoA',('solo',))))
    index=b.BOrder(s,'B-cohort','isolated-history',
        (b.BIndex('a',12,pose,(100,101),(),('egoA','solo')),
         b.BIndex('z',4,pose,tuple(range(200,232)),(245,),('egoZ',)+tuple('n'+str(k) for k in range(1,33)))),
        (('z',4,1),('a',12,0)))

    def track(actor,ego):
        grid=[]
        mask=[]
        for t in range(21):
            frame=[None]*39
            valid=(actor is not None and (t==19 if actor==245 else t==20))
            if valid:
                frame[0:2]=[0.,0.] if ego else [3.,4.]
                frame[32]=-.1 if actor==245 else 0.
                if ego:frame[33:35]=[1.,0.]
            mask.append(valid)
            grid.append(tuple(frame))
        return tuple(grid),tuple(mask)

    def encode(key,position,slots,out):
        view={'slot_ids':slots,'cand_ids':out}
        for prefix,actors in [('s0',slots+(None,)*(32-len(slots))),('cand',out)]:
            blocks=[track(actor,actor==slots[0]) for actor in actors]
            view[prefix+'_obj_trajs']=tuple(x[0] for x in blocks)
            view[prefix+'_obj_trajs_mask']=tuple(x[1] for x in blocks)
        data=dict(id=key,pose=pose,N=32 if key=='z' else 1,L=len(out),origin='isolated-history',
                  speed=None if key=='z' else .05,history=view)
        pairs=tuple((f'R:{slot}:0',tuple(t for t in slots if t!=member)+(245,),member,245)
                    for slot,member in enumerate(slots[1:],1)) if key=='z' else ()
        return api.Slice(key,key,slots[0],20,pose,slots,out,position,data,api.Witness(key,'B-cohort',pairs))

    rows=tuple(encode(*row) for row in layout)
    before=deepcopy(rows)
    def cv(batch=rows,idx=index):
        return dense.convert_b(s,s,proof,contract,idx,batch)
    inputs=cv()
    c,windows,menus=inputs
    expect('ordinary B contract by identity',c is contract,True)
    expect('original evaluation order',[w.key for w in windows],['z','a'])
    expect('heading and candidate before anchor',(windows[0].pose[20],windows[0].others[-1][0],
           windows[0].others[-1][1][19:]),((0.,0.,pi/2),'n32',((3.,4.),None)))
    expect('speed remains separate',[w.anchor_mps for w in windows],[None,.05])
    expect('actual R count and endpoints',(len(menus[0].legal),menus[0].legal[0],menus[0].legal[-1],menus[1].legal),
           (31,('n1','n32'),('n31','n32'),()))
    expect('missing witness is unknown',cv((rows[0],rows[1]._replace(swaps=None)))[2][0].legal,None)
    capture=Capture()
    replace(dense,_backend=capture).summarize(s,s,proof,contract,inputs)
    expect('B forwarding',capture.tags(),['report','increment','check'])
    reject('native permutation','B-native-order',lambda:cv(rows[::-1]))
    reject('evaluation index','B-eval-order',lambda:cv(idx=replace(index,evaluated=(('z',5,1),('a',12,0)))))
    bad=replace(index.native[1],ordered_members=index.native[1].ordered_members[::-1])
    reject('alias permutation','B-alias-order',lambda:cv(idx=replace(index,native=(index.native[0],bad))))
    witness=rows[1].swaps
    reject('short action list','coverage',lambda:cv((rows[0],rows[1]._replace(swaps=witness._replace(pairs=witness.pairs[:-1])))))
    first=witness.pairs[0]
    swapped=(first[0],first[1][::-1],*first[2:])
    bad_w=witness._replace(pairs=(swapped,)+witness.pairs[1:])
    reject('wrong consumed sequence','consumed',lambda:cv((rows[0],rows[1]._replace(swaps=bad_w))))
    def changed_frame(col,value):
        copy=deepcopy(rows)
        data=copy[1].past['history']
        frames=data['cand_obj_trajs'][0]
        changed=list(frames[19])
        changed[col]=value
        data['cand_obj_trajs']=(frames[:19]+(tuple(changed),frames[20]),)
        return copy
    reject('extra projected column','isolation',lambda:cv(changed_frame(7,1.)))
    reject('wrong time','clock',lambda:cv(changed_frame(32,0.)))
    expect('reader input preserved',rows==before,True)


saved=sys.getprofile()
sys.setprofile(trace)
try:
    six()
    trial_b()
finally:
    sys.setprofile(saved)
expect('old statistics and producer calls',old_calls,[])
print('numbered checks',len(events),'including planned negative cases',failures)
frozen()
print('freeze after',sha(rec/'freeze.txt'))
print('RESULT: PASS')
