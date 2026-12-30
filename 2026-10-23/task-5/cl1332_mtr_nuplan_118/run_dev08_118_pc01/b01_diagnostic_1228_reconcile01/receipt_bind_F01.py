"""Administrative proof receipt and exact F candidate, no process launch or J issuance."""
from pathlib import Path
import ast,contextlib,hashlib,json,os,re,sys,traceback
from datetime import datetime,timedelta
W=Path(__file__).resolve().parent
A=Path('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_G01_reconcile01.txt')
RPIN='e4672514ab974a074f7843893c08ddc8422c3602b9ddd73fddfb0120046381a2'
QPIN='8de91573c1876499781ea63c1f9aa7e47b2117eea28cec68968a7c452f63992d'
def eq(label,value,expected):
    print(label,'observed',value,'expected',expected,flush=True)
    if value!=expected:raise ValueError(label)
def sha(b):return hashlib.sha256(b).hexdigest()
def validate(b,wrapper):
    eq('PC local actual exit',wrapper,0)
    lines=b.decode().splitlines()
    eq('only original envelope',len(lines),10)
    eq('original request',lines[1:5],['SCRIPT '+str(W/'READ_EXISTING_G01.sh'),'SCRIPT_SHA256 '+QPIN,'--- remote output ---','1'])
    eq('transport',lines[6:9],['','--- end ---','SSH_EXIT 0'])
    eq('start and end',[lines[0].split(' ')[0],lines[9].split(' ')[0]],['PC_START','PC_END'])
    times=[datetime.fromisoformat(lines[i].split(' ')[1]) for i in (0,9)]
    eq('time, Taipei',all(t.utcoffset()==timedelta(hours=8) for t in times) and times[0]<=times[1],True)
    print('start',lines[0],'end',lines[-1])
    tag,rest=lines[5].split(' ',1)
    eq('admin only',tag,'G01_RECONCILE')
    x=json.loads(rest)
    eq('canonical admin reply',rest==json.dumps(x,sort_keys=True,allow_nan=False),True)
    eq('fields',sorted(x),sorted('link outer_rc parts_pin process_rc stage status'.split()))
    eq('state',[x['stage'],x['status'],x['outer_rc'],x['process_rc']],['G01','existing_verified',1,0])
    eq('integer codes',[type(x[k]) is int for k in ('outer_rc','process_rc')],[True,True])
    eq('binding shapes',all(re.fullmatch('[0-9a-f]{64}',x[k]) for k in ('link','parts_pin')),True)
    return x
def fill(template,v):
    for token,key in [(b'@G01_PROOF@','link'),(b'@G01_PARTS@','parts_pin')]:
        eq('single '+token.decode(),template.count(token),1)
        template=template.replace(token,v[key].encode())
    eq('no unfilled fields',re.findall(rb'@[A-Z][A-Z0-9_]+@',template),[])
    return template
def main(digest,wrapper):
    raw=A.read_bytes()
    eq('G independent receipt',sha(raw),RPIN)
    eq('executed request',sha((W/'READ_EXISTING_G01.sh').read_bytes()),QPIN)
    v=validate(raw,wrapper)
    template=(W/'LINKED_F01.sh.in').read_bytes()
    eq('PC tested F template',sha(template),digest)
    result=fill(template,v)
    tree=ast.parse('\n'.join(result.decode().splitlines()[4:-1]))
    fields=tree.body[-1].value.args[0].args
    eq('exact stage / worker / requirements / owed',[ast.literal_eval(node) for node in fields[:4]],
       ['F01',3,[10752,21474836480,40000000000,500000000000],[0,0,0,0]])
    eq('single reconciled ancestor',ast.literal_eval(fields[5])=={'G01':v['link']},True)
    eq('parts bound',[ast.literal_eval(n.value)==v['parts_pin'] for n in tree.body if isinstance(n,ast.Assign) and ast.unparse(n.targets[0])=='G_PARTS'],[True])
    eq('same software bytes',result.splitlines()[-3]==template.splitlines()[-3],True)
    target=W/'PENDING_F01.sh'
    with target.open('xb') as f:f.write(result)
    eq('pending request',sha(target.read_bytes()),sha(result))
    eq('original SHA after',sha(A.read_bytes()),RPIN)
    print('ADMIN_BOUND_PENDING_ISSUE only. Original G outer rc=1. No authorization, no invocation.')
if __name__=='__main__':
    with (W/'records/receipt_bind_F01.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main(sys.argv[1],int(sys.argv[2]))
        except Exception:traceback.print_exc();sys.exit(1)
