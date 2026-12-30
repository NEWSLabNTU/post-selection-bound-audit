"""Only the new bridge. Old ready.assess is called for integration, not re-tested."""
import sys
from copy import deepcopy
from pathlib import Path
from bridge import arm, layout, check_keys, check_timing, project, wire
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ndp_ready_28i'))
from ready import assess

n=0
def test(label,expected,observed):
    global n
    n+=1
    print(n,label,'expected',expected,'observed',observed,flush=True)
    if expected!=observed:
        raise AssertionError(label)

def bad(label,why,fn,*args,**kwargs):
    try:
        fn(*args,**kwargs)
    except (KeyError,ValueError) as exc:
        test(label,why,exc.args[0])
    else:
        test(label,why,'accepted')

for m in ('N1','N1b'):
    for a,suffix,index in [(0.1,'0.1','0'),(0.3,'0.3','1'),(1.0,'1','2'),(3.0,'3','3')]:
        spec=arm(m,a)
        test('A '+m,(m+'_'+suffix,index,str(a)),(spec.name,spec.index,spec.key[1]))
test('A N2',('0','1'),(arm('N2',0.01).index,arm('N2',0.1).index))
for m,a,why in [('main',0,'method'),('N2',0,'amplitude'),('N2',0.3,'amplitude')]:
    bad('A forbidden',why,arm,m,a)

ws=[dict(window_id='wB',roster=list(range(32)),outside=[62,63]),
    dict(window_id='wA',roster=list(range(32)),outside=[])]
p=layout(ws,'N1')
q=layout(ws,'N1b')
test('B slot boundary',('N1:1:1','N1:2:0','N1:31:1'),(p['wB'][0][1],p['wB'][0][2],p['wB'][0][-1]))
test('B joint boundary',('N1b:0','N1b:61'),(q['wB'][0][0],q['wB'][0][-1]))
test('B empty',((),()),q['wA'])
# Toy action iterator projections, not a generator of the legal action roster.
base=ws[0]['roster']
acts={'wB':[('S0',base,None,None),('O:x',base,None,None),('D:x',base,1,None),('R:x',base,1,62)],
      'wA':[('S0',base,None,None)]}
plan=layout(ws,'N2',acts)
test('B N2',(('S0','D:x','R:x'),('N2:window',)),plan['wB'])
bad('B no original actions','actions',layout,ws,'N2')
rows=[('wA','S0'),('wB','D:x'),('wB','S0'),('wB','R:x')]
land=[('wA','N2:window'),('wB','N2:window')]
test('B unordered projection',(4,2),check_keys(plan,rows,land))
for other in (rows[:-1], rows+[rows[1]], rows+[('wA','O:x')], rows[:-1]+[('wA','R:x')]):
    bad('B wrong rows','rows',check_keys,plan,other,land)
bad('B landed','landed',check_keys,plan,rows,land[:-1])
tm=[dict(window_id='wB',position=0,arm='N2_0.1',forwards=3),
    dict(arm='window_setup'),dict(arm='N1_0.1'),
    dict(window_id='wA',position=1,arm='N2_0.1',forwards=1)]
spec=arm('N2',0.1)
test('C interleaved',2,check_timing(spec,plan,tm))
for field,v in [('position',0),('forwards',3),('window_id','wB')]:
    bad('C boundary',field,check_timing,spec,plan,tm[:-1]+[dict(tm[-1],**{field:v})])
bad('C timing gap','timing',check_timing,spec,plan,tm[:-1])

meta=dict(model='ndpnet',seed=20261007,predictor='model',product='N2',amplitude=0.1,
          stream_amplitude=0.1,excluded_actions='O',batch='one item per model call',
          n0_sha256='toy-src',action_code_sha256='toy-code',action_table_sha256='toy-list',
          checkpoint_sha256='toy-weight')
receipt=dict(model='ndpnet',seed=20261007,predictor='model',windows=2,n0_sha256='toy-src',
             arms={'N2_0.1':dict(rows=4,landed_rows=2,sqlite_bytes=99,sha256='toy-ref')})
want=dict(model='ndpnet',seed=20261007,product='N2',amplitude=0.1,n0_sha256='toy-src',
          action_code_sha256='toy-code',action_table_sha256='toy-list',
          checkpoint_sha256='toy-weight',windows=2,
          arms={'N2_0.1':dict(rows=4,landed_rows=2,sqlite_bytes=99,sha256='toy-ref')})
test('D projection',('07',spec,'toy-ref'),project(meta,receipt,want,plan))
for key,v in [('batch','other'),('seed',20261008),('model','different'),('predictor','marker'),
              ('action_code_sha256','new'),('action_table_sha256','new'),('checkpoint_sha256','new'),
              ('n0_sha256','new'),('stream_amplitude',0.01),('excluded_actions','none')]:
    bad('D '+key,key,project,dict(meta,**{key:v}),receipt,want)
for key in ('rows','landed_rows','sqlite_bytes','sha256'):
    changed=deepcopy(receipt)
    changed['arms']['N2_0.1'][key]='bad'
    bad('D summary',key,project,meta,changed,want)
bad('D missing manifest','checkpoint_sha256',project,meta,receipt,dict(want,checkpoint_sha256=None))
bad('D mismatch block','plan arm',project,meta,receipt,want,p)
g,r=wire({}, {'06':{'usable':False}},meta,receipt,want,plan=plan)
item=r['07']['small'][('N2','0.1')]
test('E no authority',{'identity':('NDPNet','07','N2','0.1','1'),'ref':'toy-ref'},item)
test('E isolate',{'usable':False},r['06'])
test('E missing seal',True,'07.small.N2@0.1.sealed' in assess(g,r)['inventory'].gaps)
proof=dict(identity=('NDPNet','07','N2','0.1','1'),ref='toy-ref',sealed=True,digest_bound=True,inventoried=True)
g2,r2=wire(g,r,meta,receipt,want,inventory=proof)
test('E external flags',proof,r2['07']['small'][('N2','0.1')])
test('E immutable',False,'sealed' in item)
test('E one covered',[],[v for v in assess(g2,r2)['inventory'].gaps if v.startswith('07.small.N2@0.1.')])
bad('E replacement','binding',wire,g,r,meta,receipt,want,inventory=dict(proof,ref='other'))
bad('E wrong index','index conflict',wire,{'original_indices':{('N2','0.1'):'0'}},r,meta,receipt,want)
bad('E prior stamp','sealed',wire,g2,r2,meta,receipt,want,inventory=dict(proof,sealed=False))
other=dict(meta,product='N1b',amplitude=1.0,stream_amplitude=1.0)
rc=dict(receipt,arms={'N1b_1':dict(rows=62,landed_rows=62,sqlite_bytes=85,sha256='toy-curve')})
wc=dict(want,product='N1b',amplitude=1.0,arms={'N1b_1':dict(rows=62,landed_rows=62,sqlite_bytes=85,sha256='toy-curve')})
gc,rcase=wire({}, {},other,rc,wc,plan=q)
test('E independent curve',{'curve':{('N1b','1.0'):{'identity':('NDPNet','07','N1b','1.0','2'),'ref':'toy-curve'}}},rcase['07'])
print('FINISHED new interface observations',n)
