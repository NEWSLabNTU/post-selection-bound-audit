from c16 import *
import ast
base=O/'wf2/READS.tsv'
assert h(base)=='9787b49800905fb8175a39717609744f3d5a73c9c359151371d6a8a9d9ef7712'
members={}
def collect(f,name,d):
    assert name not in members and h(f)==d
    if f.suffix=='.py':ast.parse(t(f),feature_version=(3,10))
    members[name]=(d,f.relative_to(T).as_posix())
for i,line in enumerate(t(base).splitlines()):
    d,x=line.split('\t')
    f=T/x
    group='wf16/'
    if 3<=i<30:group+='readers39/'
    if 42<=i<48:group+='training/'
    if i in (34,36,49,50,51,52,53):group='review_only/'+str(i)+'/'
    collect(f,group+f.name,d)
assert len(members)==76
for root,names in [(P/'wf',['launch','output','reduced']),(T/'cl1316_wf_main',['original_release','supervisor','operator_main','bound'])]:
    for name in names:
        f=root/(name+'.py')
        collect(f,'wf16/'+f.name,h(f))
for k in ('wf16/__init__.py','wf16/entry.py','wf16/custody.py','wf16/training/consumer.py',
          'wf16/training/identity.json','wf16/BINDINGS.json','wf16/readers39/main.py','wf16/site.py',
          'wf16/same_pass.py','wf16/parent.py','wf16/original_release.py'):assert k in members
training=j(T/members['wf16/BINDINGS.json'][1])
for k,d in training['consumer'].items():assert members['wf16/training/'+k][0]==d
for k in members:
    if k.startswith('review_only/'):continue
    if k.endswith('.py'):
        node=ast.parse(t(T/members[k][1]))
        for im in ast.walk(node):
            if isinstance(im,ast.ImportFrom) and im.level:
                assert im.level==1
                names=[im.module] if im.module else [a.name for a in im.names]
                for n in names:
                    pref=k.rsplit('/',1)[0]+'/'+n.replace('.','/')
                    assert pref+'.py' in members or any(w.startswith(pref+'/') for w in members),(k,n)
prefix=sys.argv[1] if len(sys.argv)>1 else 'LAYOUT'
dst=P/'wf'/(prefix+'.tsv')
with dst.open('x',encoding='utf8',newline='\n') as fh:
    for k,(d,x) in members.items():fh.write(d+'\t'+k+'\t'+x+'\n')
print('Source map',h(dst),'total',len(members),'runtime',sum(k.startswith('wf16/') for k in members))
print('Only relative imports, selected source layout and consumer manifest checked. No candidate imported. No admin originals or delegated issuance in this map.')
