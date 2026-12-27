from context6 import *
import ast,difflib
# All changes are new copies. CL1305 is the sole source baseline for the numerical path.
diff=[]
base=77468840271
heads=3139908*30*2*8
cells=14451*5*5*30*2*8
pipe=14451*12081
slim=base-3*heads+heads+cells+pipe
extras=144021+12485664+17341200+462432
index=455191776
for p in sorted((R5/'auto/core').glob('*.py')):
 t=p.read_text('utf8')
 if p.name=='pair.py':
    t=t.replace('def historical(mod,w):\n    tops=[]','''class Heads:
    """Lazy view of validated resident ledger. No file member and no lazy disk access."""
    def __init__(self,h):
        self.y=h['traj']
        self.k=h['top1']
        need(type(self.y) is np.ndarray and type(self.k) is np.ndarray)
        need(not self.y.flags.writeable and not self.k.flags.writeable)
    def __getitem__(self,j):
        if j is Ellipsis:
            return self.y[np.arange(len(self.k)),self.k,:30,:2].astype(np.float64)
        return self.y[j,int(self.k[j]),:30,:2].astype(np.float64)

def historical(mod,w):''')
    t=t.replace('        tops.extend(winner(r) for r in H)\n    return np.stack(tops),summary','    return Heads(w.single),summary')
    t=t.replace("streams={k:[] for k in 'OU'}","streams={k:np.empty((len(w.kind),30,2),np.float32) for k in 'OU'}")
    t=t.replace('streams[name].extend(winner(r) for r in part)',"""for j,(y,p) in enumerate(part):
                need(y.dtype==p.dtype==np.float32)
                streams[name][start+j]=y[int(np.argmax(p)),:30,:2]""")
    t=t.replace('np.stack(streams[s])','streams[s]')
 if p.name=='policy.py':
    t=t.replace("u[0][0] for u in menus","np.asarray(u[0][0],np.float64) for u in menus")
    t=t.replace('Y=menus[i][0]','Y=np.asarray(menus[i][0][...],dtype=np.float64,order="C")')
    t=t.replace("v=p['menus'][i][0][r[0]] if","v=np.asarray(p['menus'][i][0][r[0]],np.float64) if")
    t=t.replace('    return dict(d=d,step=step','    return dict(d=d,step=step')
    assert t.count("np.asarray(p['menus']")==2
 if p.name=='resident.py':
    t=t.replace('available>77468840271','available>'+str(slim+extras))
    t=t.replace('independent supervisor','recorded launch parent')
 if p.name=='runner.py':
    t=t.replace('Privileged bootstrap, projection service and restricted reducer','Custodian launcher, one-time projection and restricted reducer')
    t=t.replace('guard.report_cpu_match_and_block(seed,rows,historical)','guard.report_cpu_match_and_block(seed,rows,historical)')
 if p.name=='interface.py':
    # Standard supervising parent and current process receipt instead of mandating an observer service
    t=t.replace('run.observer.', 'run.parent_records.')
 ast.parse(t)
 out('auto/core/'+p.name,t)
 diff.extend(difflib.unified_diff(lines(p),t.splitlines(),'CL1305/'+p.name,'CL1306/'+p.name,lineterm=''))
out('auto/CHANGES.diff','\n'.join(diff)+'\n')
q=[('term','bytes','meaning')]
for k,n,c in [('old',base,'H3 numeric, hashes, shared cache, archive proxy and 3 wide menus'),('remove',-3*heads,'resident H top copies removed'),('OU',heads,'both raw f32 xy30, 1 seed'),('paths',cells,'all final f64 paths'),('ipc',pipe,'redundant allowance'),('extras',extras,'projected values, features, certificates, digests'),('known',slim+extras,'index streamed'),('index',index,'separate original private sink allowance'),('all',slim+extras+index,'include even full temporary buffering')]:q.append((k,n,c))
for name,free in [('PC_board_0250',76429000000),('SV01',int(row('SV01',7).split()[-1]))]:
 q.append((name,free-slim-extras-index,'remaining before unknowns; not peak'))
tab('auto/MEMORY.tsv',q)
print(*q[-5:],sep='\n')
print('unresolved observer',[p.name for p in (R/'auto/core').glob('*.py') if 'run.observer' in p.read_text()])
