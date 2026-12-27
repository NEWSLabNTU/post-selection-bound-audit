"""Read PC source and administrative evidence only. Invented desktop records, no ledger access."""
import ast,hashlib,sys,runpy,copy
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[3]
V=D.parents[1]
H=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
sys.path.insert(0,str(D.parent))
import supply as q
def constants(path):
    out={}
    for n in ast.parse(path.read_bytes()).body:
        if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name):
            try:out[n.targets[0].id]=ast.literal_eval(n.value)
            except (ValueError,TypeError):pass
    return out
def refusal(f,*args):
    try:f(*args)
    except (ValueError,KeyError):return
    raise AssertionError('unexpected acceptance')
keyfile=T/'cl1303_keyan10_mainlines/auto/KEYS.tsv'
assert H(keyfile)=='de5d0239ee48b3d383dc93f170c7d72ee31f5066e4e950d99846b1bed5046d65'
pins={(s,k):h for s,k,h,*_ in (row.split('\t') for row in keyfile.read_text().splitlines()[1:])}
assert [pins['common',k] for k in ('a1/seal_manifest','prelabel.manifest','v0L/manifest','a1/common.npz')]==[q.A1,q.PRE,q.V0,q.COMMON]
assert tuple(pins[str(s),'a1.system'] for s in q.SEEDS)==q.SYSTEM
meta=constants(T/'cl1307_keyan10/hp/ledger.py')
assert meta['KEYS']==q.ORDER and meta['PACKAGES']==q.COMBO
cfg=dict(a1=dict(seal_manifest_sha256=q.A1),prelabel=dict(manifest_sha256=q.PRE),v0L=dict(manifest_sha256=q.V0))
table={'common.npz':q.COMMON,**{f'system_{s}.npz':v for s,v in zip(q.SEEDS,q.SYSTEM)}}
man=dict(all_checks_pass=True,windows=4817,keys_sha256=q.ORDER,a1_seal_manifest_sha256=q.A1,v0L_manifest_sha256=q.V0,
         files={f'prelabel_{s}.npz':v for s,v in zip(q.SEEDS,q.COMBO)})
q.seals(cfg,table,man)
for target in [table,man['files']]:
    for k,v in target.items():
        target[k]='0'*64
        refusal(q.seals,cfg,table,man)
        target[k]=v
print('PC references match, metadata-only stand-ins pass, 7 substituted file digests refused')
old=T/'cl1306_keyan10/auto/desktop.py'
desk=runpy.run_path(str(old))
hashobj,check=desk['H'],desk['reconcile']
plan=dict(host='241',run='SYNTHETIC',leaf='/synthetic-only')
reader=dict(bound_plan=hashobj(plan),run=plan['run'],access_count=1,parents=1,lifetimes=1,systems=list(q.SEEDS),
            previous_access_closed=True,prelog=hashobj('synthetic'),serialized_sha256=hashobj('bytes'),serialized_length=17)
t=[];rows=[];prev=reader['prelog']
for i,kind in enumerate(('pre_directory','directory_created','pre_file','file_written')):
    j=i//2
    if i%2==0:
        t.append(dict(id=str(j),op=('mkdir','exclusive')[j],target=plan['leaf']+('/WINDOW_ERRORS_MAIN.npz' if j else ''),
                      plan=hashobj(plan),count=1,owner_verified=True,current_on_use=True,after=prev,issued_before_operation=True))
    e=dict(run=plan['run'],ticket=str(j),prior=prev,kind=kind,external_confirmed=True,sequence=j+1)
    if i%2:e['request_mode']=(0o700,0o600)[j]
    if i==3:e.update(written=17,bytes_supplied=17,write_complete=True,file_sync=True,close_complete=True,
                     readback=False,write_sha256=reader['serialized_sha256'])
    rows.append(e);prev=hashobj(e)
for n in range(5):
    z=check(plan,t[:(n+1)//2],rows[:n],reader)
    assert z==dict(evaluation=1,confirmed_reservations=(n+1)//2,unclosed=n%2,complete=n==4,allow_retry=False,allow_open=False)
for i,k,v in ((0,'external_confirmed',False),(1,'request_mode',0o755),(2,'sequence',1),(3,'readback',True),(3,'file_sync',False),(3,'close_complete',False)):
    b=copy.deepcopy(rows);b[i][k]=v
    refusal(check,plan,t,b,reader)
refusal(check,plan,t,[],reader)
refusal(check,plan,[t[0],dict(t[1],after=reader['prelog'])],rows,reader)
print('PC reconcile: five prefixes and six negative cases PASS. No opening or retry returned.')
print('Two static approvals cannot both serve as issued tickets at prefix zero. File envelope must bind directory completion.')
base=T/'cl1330_hp_origin'
for sub in ('q6','q6_off'):
    if not (base/sub).exists():continue
    d=base/sub
    r=constants(d/'ho_reader.py')
    p=constants(d/'site_entry.py')
    assert constants(d/'make_release.py')['PURPOSE']==r['PURPOSE_HELDOUT']==p['EXTENDED' if sub=='q6' else 'BASE']
    print(sub,'purpose matches; supply packaged:',(d/'supply.py').is_file())
print('No real ticket or signing action, site, research input, result or live journal.')

