"""Read only administrative status and digests. Never print window details or log contents."""
import sys,json,os,time,hashlib,re
from pathlib import Path
s,package,release=sys.argv[1:]
assert s in ('07','08')
p=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fclean/h')/('MT139-CL1311-'+s+'-a01')
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def read(f):return json.loads(f.read_bytes())
def live(pid):
    return (Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r2fclean/proc')/str(pid)).is_dir()
assert p.resolve()==p and sha(p/'release.json')==release and sha(p/'code/PACKAGE.sha256')==package
print('TIME',time.time_ns(),'RELEASE',release,'PACKAGE',package)
for n in ('PARENT','START.json','formal.json','certificate.json','HOLD','CLOSED.json','COMMON_STOP','EXIT'):
    f=p/n
    if f.exists():print(n,sha(f))
if (p/'PARENT').exists():
    pid=read(p/'PARENT')
    print('PARENT_PID',pid,live(pid))
if (p/'START.json').exists():
    start=read(p/'START.json')
    assert start['parent']==pid and start['package']==package and start['release']==read(p/'release.json')
    print('SITE',start['site'])
    plan=start['site']['plan']
    for role,area in [('formal','hot'),('certificate','cold')]:
        folder=Path(plan['paths'][area])/role
        if (folder/'LEDGER.jsonl').exists():
            with (folder/'LEDGER.jsonl').open('rb') as journal:
                rows=[json.loads(line)['n_actions'] for line in journal if line.endswith(b'\n')]
            print('COUNT',role,len(rows),sum(rows))
        for phase in ('produce','original_readback'):
            k=role+'_'+phase
            if (p/(k+'.pid')).exists():
                child=read(p/(k+'.pid'))
                print(k,child,live(child))
            if (p/(k+'.exit')).exists():print('EXIT_STAGE',read(p/(k+'.exit')))
        if (p/(role+'.json')).exists():
            rec=read(p/(role+'.json'))
            assert rec['counts']==[5858,3150786] and len(rec['pins'])==4
            assert [e['rc'] for e in rec['stages']]==[0,0]
            for e in rec['stages']:
                key=e['stage']
                assert read(p/(key+'.pid'))==e['pid'] and sha(p/(key+'.log'))==e['log']
                assert all(e[k]==v for k,v in read(p/(key+'.exit')).items())
            assert rec['pins']=={f:sha(folder/f) for f in ('RUN_IDENTITY.json','HEADER.json','LEDGER.jsonl','READBACK.json')}
            assert rec['runtime_end']==sha(folder/'RUNTIME_END.json')
            print('ARM',role,rec['pins'],rec['runtime_end'])
if (p/'EXIT').exists():
    rc=read(p/'EXIT')
    print('PARENT_EXIT',rc)
    if rc or (p/'HOLD').exists():
        for log in [p/'parent.log',*(p/(r+'_'+k+'.log') for r in ('formal','certificate') for k in ('produce','original_readback'))]:
            if log.is_file():
                print('TRACE',log.name,re.findall(r'File "[^"]*/([\w.]+\.py)", line (\d+)',log.read_text(errors='replace'))[-6:])
        sys.exit(1)
    z=read(p/'CLOSED.json')
    assert z['start']==sha(p/'START.json') and z['status']=='ADMIN_CLOSED' and z['scientific_release'] is False
    assert z['arms']=={k:read(p/(k+'.json')) for k in ('formal','certificate')}
    assert z['diagnostics']['summary']==read(Path(plan['paths']['audit'])/'comparison.json')
    print('ADMIN_CLOSED',sha(p/'CLOSED.json'),z['diagnostics']['ordered_window_hashes'],z['diagnostics']['union'])
elif (p/'PARENT').exists() and not live(pid):sys.exit('UNKNOWN_EXIT')
