from pathlib import Path
import hashlib,json,re,sys,ast
work=Path(__file__).resolve().parent
prev=work.parent
T=Path.cwd()
def sha(b):
    return hashlib.sha256(b).hexdigest()
def ck(label,actual,expected):
    print(label,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise SystemExit(2)
def pinned(p,expected):
    b=p.read_bytes()
    ck(p.name,sha(b),expected)
    return b
# Custodian-local, predetermined records only. No input from a result, server, or ledger.
custody=Path(sys.argv[1])
rec=custody/'records'
single='step0 scope shape grammar types join staticmap summary supp0 deploy28 registrycode emit28'.split()
r={}
for name in single:
    pp=(rec/(name+'.pre')).read_text(encoding='utf8').splitlines()
    ck(name+' pre/post byte identities',pp==[sha((custody/(name+ext)).read_bytes()) for ext in ('.py','.plan')],True)
    outcome=(rec/(name+'.post')).read_text(encoding='utf8').splitlines()
    ck(name+' return',outcome[0],'script_plan_same=True rc=0')
    r[name]=(rec/(name+'.txt')).read_text(encoding='utf8').splitlines()
    print(name,'original line count',len(r[name]))
def item(group,field,v):
    ck(group+' '+field+'='+v,r[group].count(field+' observed= '+v+' expected= '+v),1)
item('join','station image expected only','101')
item('join','true exit','True')
item('join','PID, parent, event and return','True')
prefix='reader pin vs job observed= '
candidates=[i for i,s in enumerate(r['deploy28']) if s.startswith(prefix)]
ck('one full prior reader comparison',len(candidates),1)
i=candidates[0]
m=re.fullmatch(re.escape(prefix)+r'([0-9a-f]{64}) expected= ([0-9a-f]{64})',r['deploy28'][i])
ck('two full administrative fields',m is not None,True)
ck('reader field equality',m.group(1)==m.group(2),True)
r['deploy28'][i]=prefix+str(m.group(1)==m.group(2))+' expected= True'
item('deploy28','reader pin vs job','True')
item('emit28','emitted bytes','True')
command='72acf611b21181e43c17f640969d9d8654d98bb58e6a7581c6729bbcac52d628'
ck('historical renderer receipt',outcome[-1],'RENDER_ONLY 4982 '+command)
ck('only administrative candidate bytes',sha((custody/'ACK28_once.sh').read_bytes()),command)
rows=['seed\thistorical_intake_binding\tT1_deployment\tT1_closure\tstream_reference\tmember_reference\tactual_gates\tS_writer\tN6_donor_CG_views']
for k in ('20261006','20261007','20261008'):
    for t in ('signed ACK link','channel ACK link','complete'):
        item('join',k+' '+t,'True')
    item('deploy28','station image '+k,'START_BOUND')
    for t in ('member','actual_gates','ledger'):
        item('staticmap',k+' '+t,'UNVERIFIED')
    item('staticmap',k+' S','WRITER_PAIR_ONLY')
    for t in ('N6','S_donor','CG'):
        item('staticmap',k+' '+t,'NO_DIRECT_GATE_IN_VIEW')
    rows.append(k+'\tMATCH\tSTART_BOUND\tMATCH\tUNVERIFIED\tUNVERIFIED\tUNVERIFIED\tWRITER_PAIR_ONLY\tNO_DIRECT_GATE_IN_VIEW')
out='\n'.join(rows)+'\n'
with (work/'records'/'custody.tsv').open('xb') as fp:fp.write(out.encode('ascii'))
print(out,end='')
print('Original operator scope. Twelve stored checks reused. Request only. Not issued. Image supersedes pre-J/G state only.')
