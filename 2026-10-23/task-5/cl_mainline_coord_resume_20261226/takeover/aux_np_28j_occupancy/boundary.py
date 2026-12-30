"""New occupancy-only cases. No imports from the producer or the prior suite."""
from copy import deepcopy
from bridge_occupancy import arm, keys, layout, check_keys, check_timing, project

count=0
def expect(label, want, got):
    global count
    count+=1
    print(count,label,'expected',want,'observed',got,flush=True)
    if want != got:
        raise AssertionError(label)

def reject(label, reason, fn, *args):
    try:
        fn(*args)
    except ValueError as exc:
        expect(label,reason,str(exc))
    else:
        expect(label,reason,'accepted')

def window(wid,occupied,out=()):
    return dict(window_id=wid,sdc_id=91,roster=[91]+list(occupied),outside=list(out))

ego=window('z',[])
short=window('b',[70,15])
full=window('a',range(41,72))
swap=window('l',range(41,72),[90,14])
wins=[ego,short,full,swap]
thin=[('S0',[91,70,15],None,None),('D:1',[91,15],70,None),
      ('D:2',[91,70],15,None),('O:1',[91,15,70],70,70),('O:2',[91,70,15],15,15)]
# Independent fixtures use actor values and list removal, not slot slicing.
native=[91]+list(range(41,72))
deletes=[]
replacements=[]
permutations=[]
for actor in range(41,72):
    remaining=native.copy()
    remaining.remove(actor)
    i=actor-40
    deletes.append(('D:'+str(i),remaining,actor,None))
    replacements.extend([('R:%d:0'%i,remaining+[90],actor,90),
                         ('R:%d:1'%i,remaining+[14],actor,14)])
    permutations.append(('O:'+str(i),remaining+[actor],actor,actor))
base=[('S0',native,None,None)]+deletes
source={'z':[('S0',[91],None,None)], 'b':thin,
        'a':base+permutations,'l':base+replacements+permutations}
for m in ('N1','N1b','N2'):
    for label,w,why in [
        ('no center',dict(ego,roster=[]),'K31'),
        ('overflow',dict(full,roster=native+[7]),'K31'),
        ('outside without full',dict(short,outside=[9]),'K31'),
        ('center misplaced',dict(short,sdc_id=15),'SDC'),
        ('duplicate roster',dict(short,roster=[91,70,70]),'duplicate actor'),
        ('cross duplicate',dict(swap,outside=[90,41]),'duplicate actor'),
        ('outside duplicate',dict(swap,outside=[90,90]),'duplicate actor')]:
        reject(m+' '+label,why,keys,w,m,source[w['window_id']])

for m in ('N1','N1b'):
    plan=layout(wins,m)
    for wid in ('z','b','a'):
        expect(m+' empty '+wid,((),()),plan[wid])
    pair=plan['l']
    edge=('N1:1:0','N1:1:1','N1:2:0','N1:31:1') if m=='N1' else ('N1b:0','N1b:1','N1b:2','N1b:61')
    expect(m+' edge',edge,(*pair[0][:3],pair[0][-1]))
    expect(m+' draws',(62,62,True),(len(pair[0]),len(pair[1]),pair[0]==pair[1]))
    projected=[('l',k) for k in pair[0]]
    reject(m+' extra','rows',check_keys,plan,projected+[('b',edge[0])],projected)
    reject(m+' changed','rows',check_keys,plan,projected[:-1]+[('l','wrong')],projected)

p=layout(wins,'N2',source)
expect('ego only',(('S0',),()),p['z'])
expect('short',(('S0','D:1','D:2'),('N2:window',)),p['b'])
expect('no outside',(32,'D:31',('N2:window',)),(len(p['a'][0]),p['a'][0][-1],p['a'][1]))
expect('eligible edges',(94,'D:31','R:1:0','R:1:1','R:2:0','R:31:1'),
       (len(p['l'][0]),*p['l'][0][31:35],p['l'][0][-1]))
expect('O filtered',False,any(k.startswith('O:') for ks,_ in p.values() for k in ks))
for label,changed in [('drop D',thin[:1]+thin[2:]),('swap D',[thin[0],thin[2],thin[1],*thin[3:]]),
                      ('extra D',thin+[thin[1]]),('drop native',thin[1:]),
                      ('drop O',thin[:-1]),('wrong S0',[('S0',[91,15,70],None,None)]+thin[1:])]:
    reject(label,'actions',keys,short,'N2',changed)
for label,j,v in [('position',1,[91,90]+list(range(42,72))),('old actor',2,42),('new actor',3,14)]:
    bad=deepcopy(source['l'])
    changed=list(bad[32])
    changed[j]=v
    bad[32]=tuple(changed)
    reject(label,'actions',keys,swap,'N2',bad)
reject('missing replacement','actions',keys,swap,'N2',source['l'][:32]+source['l'][33:])
rows=[(w,a[0]) for w in ('l','a','b','z') for a in source[w] if a[0][0]!='O']
land=[(w,'N2:window') for w in ('b','a','l')]
expect('raw vs landed',(130,3),check_keys(p,rows,land))
reject('phantom landing','landed',check_keys,p,rows,land+[('z','N2:window')])
reject('short landing','landed',check_keys,p,rows,land[1:])
reject('unfiltered O','rows',check_keys,p,rows+[('b','O:1')],land)
reject('missing D','rows',check_keys,p,[v for v in rows if v!=('b','D:2')],land)
reject('missing S0','rows',check_keys,p,rows[:-1],land)

timing=[dict(window_id=w,position=j,forwards=n,arm='N2_0.01')
        for j,(w,n) in enumerate([('z',1),('b',3),('a',32),('l',94)])]
spec=arm('N2',0.01)
expect('mixed timing',4,check_timing(spec,p,timing))
for field,value in [('position',0),('window_id','a'),('forwards',2)]:
    bad=deepcopy(timing)
    bad[1][field]=value
    reject('timing '+field,field,check_timing,spec,p,bad)

meta=dict(model='ndpnet',seed=20261006,predictor='model',product='N2',amplitude=0.01,
          stream_amplitude=0.01,excluded_actions='O',batch='one item per model call',
          n0_sha256='mock-src',action_code_sha256='mock-code',action_table_sha256='mock-list',
          checkpoint_sha256='mock-weight')
receipt=dict(model='ndpnet',seed=20261006,predictor='model',windows=4,n0_sha256='mock-src',
             arms={'N2_0.01':dict(rows=130,landed_rows=3,sqlite_bytes=101,sha256='mock-ref')})
expected=dict(meta,windows=4,arms={'N2_0.01':dict(rows=130,landed_rows=3,sqlite_bytes=101,sha256='mock-ref')})
expect('mixed project',('06',spec,'mock-ref'),project(meta,receipt,expected,p))
for label,w,pair in [('phantom','z',(('S0',),('N2:window',))),
                     ('no landing','b',(('S0','D:1','D:2'),())),
                     ('missing interior','b',(('S0','D:2'),('N2:window',))),
                     ('wrong order','b',(('S0','D:2','D:1'),('N2:window',))),
                     ('bad R','b',(('S0','D:1','D:2','R:1:0'),('N2:window',)))]:
    bad=dict(p)
    bad[w]=pair
    reject('plan '+label,'plan arm',project,meta,receipt,expected,bad)
print('FINISHED occupancy-only observations',count)
