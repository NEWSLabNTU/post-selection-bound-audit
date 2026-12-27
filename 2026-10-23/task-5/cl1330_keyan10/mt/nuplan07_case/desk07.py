"""PC custody adapter. No transport invocation. Use only after the original issuer
and coordinator have verified the scope of the externally supplied grant and case.
This process neither authorizes nor releases any task."""
from pathlib import Path
import argparse,base64,hashlib,importlib.util,json,os,re,sys,zipfile

D=Path(__file__).resolve().parent
T=D.parents[2]
X=T/'cl829_mtr_formal_training_entry/exec'
U=X/'eval_4090_118_20261212'
A=X/'cl1330_nuplan_pc_20261222/a1_rebind_01'
PINS='4f9c5584420ee08bfed1e82c0b19a0e7ffc4dbe3f938a75b9b33198e96b13d95'
HOST='GPU-911e7491-9515-5b40-860a-2a3e24c60be8'
def check(v):
    if not v:raise ValueError('MTR 07 original receipt or scope mismatch')
def sha(b):return hashlib.sha256(b).hexdigest()
def encode(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=False).encode()
def unique(items):
    d={}
    for k,v in items:
        check(k not in d)
        d[k]=v
    return d
def pin(p,h):
    b=p.read_bytes()
    check(sha(b)==h)
    return b
def parse(b):return json.loads(b,object_pairs_hook=unique)
def put(p,b):
    with p.open('xb') as f:
        f.write(b)
        f.flush()
        os.fsync(f.fileno())
    check(p.read_bytes()==b)
def bound_module(name,p,h):
    pin(p,h)
    spec=importlib.util.spec_from_file_location(name,p)
    obj=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj
def check_case():
    pin(U/'tools/run118.py','93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6')
    pin(T/'cl820_labdrive_loader/exec/transport.py','4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3')
    raw=pin(D/'CASE07.pyz',PINS)
    with zipfile.ZipFile(D/'CASE07.pyz') as z:
        check(z.read('CASE.json')==(D/'CASE.json').read_bytes() and z.read('__main__.py')==(D/'case07.py').read_bytes())
        case=parse(z.read('CASE.json'))
        check(len(z.namelist())==len(set(z.namelist()))==19 and len(case['deploy'])==13)
        for p,h in case['deploy'].items():check(sha(z.read('payload/'+p))==h)
        check(z.read('ENTRY07_r4.txt')==pin(A/'ENTRY07_r4.txt',case['entry']))
        check(z.read('ROLES07.sha256')==pin(A/'ROLES07.sha256',case['roles']))
        check(sha(z.read('judge07.py'))==case['judge'])
    receiver=bound_module('receiver',A/'receive07.py',case['receiver'])
    jobs,pairs,_,_,_=receiver.roles()
    check(set(jobs)=={r['name'] for r in case['jobs'].values()} and set(pairs)==set(case['comparisons']))
    return case,raw,receiver

def script(case,raw,ticket,k,mb):
    check(k in ['install','final',*case['jobs'],*case['comparisons']])
    check(type(mb) is int and mb>=0 and (k in case['jobs'] or mb==0))
    p=case['cwd']+'/tools/CASE07_'+PINS[:16]+'.pyz'
    prog='nvidia-smi -i '+HOST+' --query-gpu=uuid --format=csv,noheader | grep -Fx '+HOST+' >/dev/null || exit 2\n'
    prog+='set -euo pipefail\numask 077\ncd '+case['cwd']+'\n'
    if k=='install':
        prog+='set -C\nbase64 -d > '+p+" <<'MTR07_PAYLOAD'\n"+base64.encodebytes(raw).decode()+'MTR07_PAYLOAD\n'
    prog+="printf '%s  %s\\n' "+PINS+' '+p+' | sha256sum -c --status -\n'
    prog+='exec '+case['python']+' -I -B '+p+' '+PINS+' '+ticket['number']+' '+ticket['grant']+' '+k
    if k in case['jobs']:prog+=' '+str(mb)
    prog+='\n'
    # Check the transport's existing restriction before saving any dispatch.
    import ast
    tree=ast.parse((U/'tools/run118.py').read_text(encoding='utf-8'))
    pat=next(n.value.args[0].value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='DENY')
    check(not re.search(pat,prog))
    return prog.encode()

def load_record(root,stem,expected):
    sp=root/(stem+'.sh')
    check(sp.read_bytes()==expected)
    raw=(U/'records'/(stem+'.txt')).read_bytes().replace(b'\r\n',b'\n')
    lines=raw.splitlines()
    check(lines[0].startswith(b'PC_START ') and lines[1].decode()==('SCRIPT '+str(sp.resolve())))
    check(lines[2].decode()==('SCRIPT_SHA256 '+sha(expected)) and lines[3]==b'--- remote output ---')
    check(lines[-3:-1]==[b'--- end ---',b'SSH_EXIT 0'] and lines[-1].startswith(b'PC_END '))
    obj=parse(b'\n'.join(lines[4:-3]))
    return obj,sha(raw)
def history(case,raw,ticket,root):
    attested={};issued=set();packet=None;used=set();installed=False;hashes={}
    events=sorted(root.glob('S*.json'))
    for idx,ev in enumerate(events):
        check(ev.name=='S%03d.json'%idx and packet is None)
        e=parse(ev.read_bytes())
        k=e['stage'];stem='mt07_'+ticket['number']+'_'+ev.stem
        check(k not in used and e['ticket']==ticket and (k=='install')!=installed)
        rec,h=load_record(root,stem,script(case,raw,ticket,k,e['unreflected']))
        hashes[ev.stem]=h
        check(rec['ticket']==ticket)
        if k=='install':
            check(rec['phase']=='installed' and rec['stack'][:4]==['3.10.12','2.11.0+cu128','12.8',91900])
            installed=True
        elif k=='final':
            check(issued==set(case['jobs'])|set(case['comparisons']))
            packet=rec['records']
        else:
            check(rec['slot']==k)
            if rec.get('state')=='NOT_ISSUED':
                check(k in case['jobs'] and rec['unreflected']==e['unreflected'] and
                      rec['free']-e['unreflected']<case['jobs'][k]['mb'])
                continue
            check(type(rec['exit']) is int and rec['exit']==0 and re.fullmatch('[0-9a-f]{64}',rec['start']))
            if k in case['jobs']:
                n=case['jobs'][k]['name']
                expected={('RESULT',n),('HEAD',n)}
            else:
                check(set(case['comparisons'][k]['parents'])<=issued)
                expected={('CMP',k)}
            for v in rec['evidence']:
                key=(v['kind'],v['name'])
                check(key in expected and key not in attested and v['issue']==ticket['number'])
                expected.remove(key)
                attested[key]=v
            check(not expected)
            issued.add(k)
        used.add(k)
    return len(events),issued,attested,packet,hashes

def main():
    pa=argparse.ArgumentParser()
    pa.add_argument('mode',choices=['verify','prepare','accept'])
    pa.add_argument('number',nargs='?')
    pa.add_argument('grant_file',type=Path,nargs='?')
    pa.add_argument('grant_sha',nargs='?')
    pa.add_argument('stage',nargs='?')
    pa.add_argument('unreflected',type=int,nargs='?')
    a=pa.parse_args()
    case,raw,receiver=check_case()
    if a.mode=='verify':
        check(a.number is None)
        print('STATIC ONLY 19/19, 13 deploy, 18 roles, 7 checks, 4 comparisons, receiver and transport pins. No issue.')
        return
    check(re.fullmatch('[A-Za-z0-9][A-Za-z0-9_.-]{0,80}',a.number) and a.grant_file and a.grant_sha)
    check(pin(a.grant_file,a.grant_sha))
    ticket=dict(case=PINS,number=a.number,grant=a.grant_sha,roles=case['roles'])
    root=D/('issue_'+a.number)
    if a.mode=='prepare' and a.stage=='install':
        root.mkdir()
        put(root/'ticket',encode(ticket))
    check(parse((root/'ticket').read_bytes())==ticket and not (root/'reserved').exists())
    count,issued,attested,packet,hashes=history(case,raw,ticket,root)
    if a.mode=='accept':
        check(a.stage is None and packet is not None and len(attested)==18)
        def reserve(n):
            check(n==a.number)
            put(root/'reserved',encode(dict(ticket=ticket,records=hashes)))
            return True
        result=receiver.accept(dict(number=a.number,roles_sha256=case['roles'],attested=attested),packet,reserve)
        put(root/'accepted',encode(result))
        print(result)
        return
    k=a.stage
    check(k and packet is None and k not in issued and (count==0)==(k=='install'))
    if k in case['comparisons']:check(set(case['comparisons'][k]['parents'])<=issued)
    if k=='final':check(len(issued)==11 and len(attested)==18)
    check((k in case['jobs'])==(a.unreflected is not None))
    b=script(case,raw,ticket,k,a.unreflected or 0)
    stage='S%03d'%count
    stem='mt07_'+a.number+'_'+stage
    check(not (U/'records'/(stem+'.txt')).exists())
    put(root/(stage+'.json'),encode(dict(ticket=ticket,stage=k,unreflected=a.unreflected or 0)))
    sp=root/(stem+'.sh')
    put(sp,b)
    print('Script',sp,'SHA256',sha(b),'Record',stem+'.txt')
    print('Original custodian only. Verify issue, scope, script, case, commitments and remaining time before the single approved invocation.')
if __name__=='__main__':main()
