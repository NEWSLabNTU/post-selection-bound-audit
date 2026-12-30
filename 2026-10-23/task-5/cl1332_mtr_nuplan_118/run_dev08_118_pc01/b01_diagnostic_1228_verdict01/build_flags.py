"""Make a read-only, two-document projection bound solely to the supplied PC evidence."""
from pathlib import Path
import ast,hashlib,json,contextlib,sys,traceback
W=Path(__file__).resolve().parent
def eq(k,v,t):
    print(k,'observed',v,'expected',t,flush=True)
    if v!=t:raise ValueError(k)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(name,pin):
    p=Path(name)
    b=p.read_bytes()
    eq(p.name,sha(b),pin)
    return b
def derive():
    request=read('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_D01.sh','54f2deb796a0789bec0ffad36bf2fe24a2451f44c1f065b9dc409b87673144ec')
    log=read('cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_cause28_r2_D01.txt','902e4e7618d9c35882a8540d00b8cbc940dbe4f41803c936ef3802deda4cd46a')
    received=read('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/records/receive_D01_r2.txt','beb632a459b02205fd5a0ad799806011916a3f0f8ca64e3d47b340d62aa813e8')
    eq('admin prior',received.decode().splitlines()[-1].startswith('ADMIN_ONLY D01 criteria_stop '),True)
    lines=log.decode().splitlines()
    eq('command',lines[1:3],['SCRIPT '+str(Path('cl1332_mtr_nuplan_118/run_dev08_118_pc01/b01_diagnostic_1228_r2/REQ_D01.sh').resolve()),'SCRIPT_SHA256 '+sha(request)])
    eq('terminal roles',[s.split(' ',1)[0] for s in lines[9:12]],['PROCESS_EXIT','REVIEW','END_08_DIAG'])
    proc,review,end=[json.loads(s.split(' ',1)[1]) for s in lines[9:12]]
    eq('outer exits',[(x['stage'],x['rc']) for x in (proc,review,end)],[('D01',3)]*3)
    eq('state',[review['state'],review['workers'],lines[-2]],['criteria_stop',3,'SSH_EXIT 3'])
    body=request.decode().splitlines()
    tree=ast.parse('\n'.join(body[4:-1]))
    defs={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    val=lambda k:ast.literal_eval(defs[k])
    args=tree.body[-1].value.args[0].args
    eq('assigned',[ast.literal_eval(args[j]) for j in (0,1,5)],['D01',3,{}])
    eq('identity',[val('CASE'),val('SEED')],['DEV08_CAUSE28_R2',20261008])
    for name in ("E=Path('/home/thsxw/mtr_eval_118_20261212')","P=E/'prod_r1'","    return P/(CASE+'_'+stage)"):
        eq('root declaration',body.count(name),1)
    inner,prog=val('BUNDLE')['precision28.py']
    eq('original precision',sha(inner.encode()),prog)
    eq('original rule names',"rules = dict(D1=bool(d1), D2=bool(d2), D3=bool(d3), D4=bool(d4))" in inner,True)
    eq('original outcome',"gate='B10_CAUSE'" in inner and 'orders_sha256=a.orders_sha' in inner,True)
    case=dict(group=val('CASE'),seed=val('SEED'),checkpoint=val('CK'),job=val('JOB_SHA'),model_program=val('CODE'),
              orders=val('ORDERS'),gate=val('GATE'),inputs=val('WL'),stamped_by='D01')
    return dict(case=case,program=prog,detail=val('DETAIL'),python=val('PY'),proof=review['proof'],rc=proc['rc'])
CODE=r'''
import hashlib,json,stat,os,sys,socket
from pathlib import Path
class Reject(Exception):pass
def need(ok,code):
    if not ok:raise Reject(code)
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x,pretty=False):
    return (json.dumps(x,sort_keys=True,indent=1 if pretty else None,allow_nan=False)+'\n').encode()
def obj(b,pretty=False):
    x=json.loads(b)
    need(type(x) is dict and b==enc(x,pretty),'format')
    return x
def read_one(path):
    p=Path(path)
    need(p.resolve(strict=True)==p and stat.S_ISREG(p.lstat().st_mode),'file')
    ident=lambda s:(s.st_dev,s.st_ino,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
    with os.fdopen(os.open(p,os.O_RDONLY|os.O_NOFOLLOW),'rb') as f:
        start=os.fstat(f.fileno())
        need(stat.S_ISREG(start.st_mode) and ident(start)==ident(p.lstat()),'identity')
        buf=f.read()
        need(len(buf)==start.st_size and ident(start)==ident(os.fstat(f.fileno()))==ident(p.lstat()),'stability')
        return buf
def check(binding,get):
    rv=get('review.json')
    need(sha(rv)==binding['proof'],'review_pin')
    x=obj(rv)
    need(x['stage']=='D01' and x['parents']=={} and enc(x['case'])==enc(binding['case']),'case')
    need(type(x['rc']) is int and x['rc']==binding['rc']==3 and x['state']=='criteria_stop','original_exit')
    need(type(x['workers']) is int and x['workers']==3 and enc(x['worker_rc'])==enc([0,0,0]),'worker')
    sm=get('result/SUMMARY.json')
    need(sha(sm)==x['summary'],'summary_pin')
    m=obj(sm,True)
    need(m['gate']=='B10_CAUSE' and m['program_sha256']==binding['program'] and m['labels_read'] is False and
         m['job_sha256']==binding['case']['job'] and m['orders_sha256']==binding['case']['orders'] and
         m['b10_detail_sha256']==binding['detail'],'summary_identity')
    need(type(m['workers']) is int and type(m['parts']) is int and m['workers']==m['parts']==x['workers'] and
         enc(m['worker_rc'])==enc(x['worker_rc']),'worker')
    bits=m['rules']
    names=['D1','D2','D3','D4']
    need(type(bits) is dict and list(bits)==names,'rule_ids')
    need(all(type(bits[k]) is bool for k in names),'native_bool')
    need(m['status']=='fail','status')
    need(not all(bits.values()),'contradiction')
    return dict(stage='D01',status='verified_stop',rules={k:bits[k] for k in names})
ROOT=Path('/home/thsxw/mtr_eval_118_20261212/prod_r1/DEV08_CAUSE28_R2_D01')
def run():
    try:
        need(socket.gethostname()=='newslab-118-server' and sys.executable==BOUND['python'],'host')
        data=check(BOUND,lambda k:read_one(ROOT/k))
    except Exception as err:
        print('D01_FLAGS_STOP',str(err) if isinstance(err,Reject) else type(err).__name__,flush=True)
        return 1
    print('D01_FLAGS',json.dumps(data,sort_keys=True,allow_nan=False),flush=True)
    return 0
'''
def main():
    c=derive()
    source=CODE+'\nBOUND='+repr(c)+'\nsys.exit(run())\n'
    compile(source,'<two existing files>','exec')
    raw=('nvidia-smi -i 1 --query-gpu=index --format=csv,noheader,nounits || exit $?\nset -eu\numask 077\nexec '+
         c['python']+" -IBS -X utf8 - <<'END_FLAGS'\n"+source+'END_FLAGS\n').encode()
    p=W/'READ_D01_FLAGS.sh'
    with p.open('xb') as out:out.write(raw)
    eq('read candidate',sha(p.read_bytes()),sha(raw))
    print('No authority, no remote call.')
if __name__=='__main__':
    with (W/'records/build_flags.txt').open('x',encoding='utf-8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
