"""28I predeclared local checks. Run exactly once per fresh test area."""
import functools
import hashlib
import json
import multiprocessing as mp
import os
from pathlib import Path
import sys

here=Path(__file__).resolve().parent
root=here.parents[1]
files=[
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/route10.py",
  "c5eebc09487dbfbea37bb8473b4559d1043c8d4d67edea7f0c4e43985bafe5f9"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_ad2_pc28/ad2_join.py",
  "739ae52ed738d84f5a3231ec5b1ee8feac35796f721293b6f3c3a1b1af0b464a"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_w10_index28/index10.py",
  "242f0ecd16412a5dd5e3ae18aba413283dbb495d6913cb93b6f610b6ba4432a6"
 ],
 [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/aux_W10_28h/check10.py",
  "7e2fc1cde8bcbf5aa44909b71ca88960a0267d098ab177d28c9adccfe00e3b0d"
 ]
]
def eq(tag,got,want):
    print(tag,'observed=',got,'expected=',want,flush=True)
    if type(got) is not type(want) or got!=want:
        raise SystemExit(1)

def check_code(stage):
    for f,h in files:
        eq(stage+Path(f).name,hashlib.sha256((root/f).read_bytes()).hexdigest(),h)

if __name__=='__main__':
    check_code('before.')
sys.path[:0]=[str(here)]+[str((root/f).parent) for f,_ in files[:3]]
import mock_receiver as fake
import spend_i as api

def read(p):
    return json.loads(p.read_bytes())

def write(p,o):
    with p.open('xb') as dst:
        dst.write(json.dumps(o,sort_keys=True).encode('ascii'))

def exercise(base,which,mode='normal'):
    scope,packet=fake.fixture(fake.seeds[which])
    fn=functools.partial(fake.deliver,mode=mode)
    try:
        result=api.issue(base,scope,packet,fn,budget_ns=(10**9 if mode=='late' else 60*10**9))
    except api.Stop as e:
        return str(e)
    return result['state']

def rival(base,barrier,who):
    barrier.wait(timeout=60)
    verdict=exercise(base,0)
    write(base/who,[os.getpid(),verdict])

def race(base,names):
    ctx=mp.get_context('spawn')
    barrier=ctx.Barrier(len(names))
    children=[ctx.Process(target=rival,args=(base,barrier,n)) for n in names]
    for x in children:
        x.start()
    for name,x in zip(names,children):
        x.join(90)
        eq(name+'.process.exit',x.exitcode,0)
        eq(name+'.process.pid',read(base/name)[0],x.pid)
        x.close()
    return [read(base/n) for n in names]

def folder(base,i=0):
    return base/('DenseTNT-T3-'+str(i))

def receipt(base,i,issuer):
    scope,packet=fake.fixture(fake.seeds[i])
    v=api.verify(base,scope,packet)
    dest=folder(base,i)
    intent=read(dest/'intent')
    eq('issuer',intent['issuer'],issuer)
    eq('same-scope',[intent[k] for k in ('seed','release','access')],
       [scope.target,scope.release,scope.access])
    outer=read(dest/'outer')
    eq('exit/late/same worker/child/issuer',[outer['exit'],outer['late'],
        read(dest/'entered')['worker']==outer['worker']==v['worker'],
        outer['worker']!=issuer,outer['issuer']==issuer],[0,False,True,True,True])
    eq('accepted reread',read(dest/'accepted'),v)
    eq('four distinct',len(set(v['groups'])),4)
    eq('no hold',(dest/'hold').exists(),False)
    arms=[read(dest/('arm'+str(j))) for j in range(4)]
    eq('group binding',[(arm['slot'],arm['body']['method'],arm['body']['index'],
                           len(arm['body']['heads']),arm['body']['seed']==scope.target,
                           arm['worker']==outer['worker'],arm['task']==v['task']) for arm in arms],
       [(0,'N1','0',1,True,True,True),(1,'N1b','0',1,True,True,True),
        (2,'N2','0',0,True,True,True),(3,'N2','1',0,True,True,True)])
    eq('arm original bytes',[hashlib.sha256((dest/('arm'+str(j))).read_bytes()).hexdigest()
                              for j in range(4)],v['groups'])

def known_area(name):
    place=here/'mock'/('lab_'+name)
    place.mkdir(mode=0o700)
    return place

def run():
    for mod,(f,_) in zip((api.old,api.old.ad,api.old.ix),files[:3]):
        eq(mod.__name__+'.location',Path(mod.__file__).resolve()==root/f,True)
    original=(root/files[3][0]).read_text('utf8').splitlines()[24:69]
    eq('builder only',(here/'mock_receiver.py').read_text('utf8').splitlines()[7:52]==original,True)
    expect=read(here/'expected_i.json')
    base=known_area('independent')
    pair=race(base,('first','second'))
    eq('rival outcomes',sorted(code for _,code in pair),expect['contest'])
    eq('simultaneous peers',len(set(pid for pid,_ in pair)),2)
    win=next(pid for pid,code in pair if code=='TOY_T3_ACCEPTED')
    stable=(folder(base)/'accepted').read_bytes()
    eq('new process consumed?',race(base,('third',))[0][1],expect['again'])
    eq('untouched',stable==(folder(base)/'accepted').read_bytes(),True)
    receipt(base,0,win)
    for j in (1,2):
        eq('other seed '+str(j),exercise(base,j),expect['other'])
        receipt(base,j,os.getpid())
    # Standalone orphan and hold fixtures. No mutation of a positive record.
    stale=known_area('orphan')
    folder(stale).mkdir()
    eq('orphan',exercise(stale,0),expect['orphan'])
    eq('no child after orphan',(folder(stale)/'entered').exists(),False)
    for mode,want in expect['faults'].items():
        fault=known_area(mode)
        result=exercise(fault,0,mode)
        dest=folder(fault)
        outer=read(dest/'outer')
        print(mode,'observed native elapsed_ns',outer['elapsed_ns'],
              'expected >0 and late flag',want[2],flush=True)
        budget=read(dest/'intent')['budget_ns']
        eq(mode+'.clock',(outer['elapsed_ns']>0,outer['elapsed_ns']>budget),(True,want[2]))
        eq(mode,[result,outer['exit'],outer['late'],
                 sum((dest/('arm'+str(j))).is_file() for j in range(4)),
                 (dest/'return').is_file()],want)
        eq(mode+'.hold',(read(dest/'hold')['reason'],(dest/'accepted').exists(),
                          (dest/'late').exists()),(want[0],False,want[2]))
        eq(mode+'.spent',exercise(fault,0),expect['again'])
        try:
            api.verify(fault,*fake.fixture(fake.seeds[0]))
        except api.Stop as e:
            eq(mode+'.review',str(e),'held')
        else:
            raise AssertionError('positive on held case')
    check_code('after.')
    print('T3_28I_LOCAL_ONLY_DONE')

if __name__=='__main__':
    run()
