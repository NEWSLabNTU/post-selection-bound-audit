"""Current signed role only. No phase other than the one original software admission."""
from pathlib import Path
import hashlib,sys,json,re,datetime
D=Path(__file__).resolve().parent
T=D.parents[8]
A=T/'cl_mainline_coord_resume_20261226/takeover'
ORDER='f6cd3ad049858f98d66daaa5027cd7695fcd28abb410f419bb4931b83dc068f8'
PROOF='a3843e1597e65fddcb7c328ec886cf35e656cea3406d6af5778b3abd2ed65bbe'
ISSUER='37e4918a0e865b04d3c6392df1de98f2b91a9f0cc7bc1e8146e8b2413eab522c'
def sha(b):return hashlib.sha256(b).hexdigest()
state='public'
def ok(s,t):
    print(s,'observed=',bool(t),'expected=',True,flush=True)
    if not t:raise ValueError(s)
def main():
    global state
    ok('self',sha(Path(__file__).read_bytes())==sys.argv[1] and Path.cwd()==T)
    ok('duty',sha((D/'DUTY_FIRST31.txt').read_bytes())=='8d89ae5c26ed1880076070120bce0d27e148c45b0ba5efad329b638d4761cccc')
    proof=(A/'CLAIMS_DT_INSTALL_31B1.txt').read_bytes()
    lines=proof.decode('utf-8-sig').splitlines()
    ok('signed receipt',sha(proof)==PROOF and lines[-1]=='RESULT: PASS' and lines[1]=='draft sha256 after fill: '+ORDER)
    doc=(A/'DT_INSTALL_31B1.md').read_bytes()
    ok('order',sha(doc)==ORDER)
    ok('mutated copy refused',sha(doc+b' ')!=ORDER)
    s=doc.decode('utf-8-sig')
    q=re.findall(r'^(C\d+) \| (exec|sha) \| T5\\([^|]+?) \| ([0-9a-f]{64})\s*$',s,re.M)
    ok('bound roles',len(q)==len({k for k,_,_,_ in q})==31)
    refs={}
    for k,role,path,h in q:
        p=T/path
        ok(k,p.resolve()==p and p.is_relative_to(T) and sha(p.read_bytes())==h)
        refs[k]=(p,h)
    for a,b in [('C7296','C7297'),('C7691','C7692'),('C7795','C7796')]:
        v=refs[b][0].read_text('utf-8-sig').splitlines()
        ok('pair '+a,v[1]=='draft sha256 after fill: '+refs[a][1] and v[-1]=='RESULT: PASS')
    ok('self protected issuer',refs['C7775']==(D/'work/install_ready/issue_o_r2.py',ISSUER))
    cfg=json.loads(refs['C7763'][0].read_bytes())
    expected='PC candidate 338490 '+cfg['request']
    ok('byte field',refs['C7783'][0].read_text('utf8').splitlines()[76]==expected and
       '| 77 | contains "'+expected+'"' in s and cfg['transport']==338490)
    ok('preparation',cfg['software_nodes']==126 and cfg['forecast_at_4096']<=4*1024*1024 and cfg['software_nodes']<=256)
    ok('revision',s.count('WRITE | 241 | /dev/null ')==1 and 'NOWRITE | 241 | /dev/null' not in s)
    head=b'nvidia-smi --help >/dev/null 2>&1 || exit $?\n'
    business=D/'work/variant/render_n.py'
    ok('business software name',sha(business.read_bytes())=='e44df55f4cb2b433623d0b6a77fe9b5e75c7340a55b18eae89ec32121df21729')
    ok('business device also discards help',b'ENV="'+head[:-1]+b'\\n' in business.read_bytes())
    state='new protected role'
    sys.path.insert(0,str(refs['C7775'][0].parent))
    import issue_o_r2 as u
    ok('bound source',Path(u.__file__)==refs['C7775'][0] and u.T==T and u.j.PIN==cfg['request'] and
                         u.j.DOMAIN=='P12_DT_31B_AUDIT01' and u.z.ATTEMPT=='P12_DT_INSTALL_31B01')
    u.z.flags()
    with u.x.locked() as (root,user):
        raw=u.z.opening(root,user)
        ok('unused and help',len(raw)==338490 and raw.startswith(head) and sha(raw)==cfg['request'])
        u.verify_attachment(user,root,ISSUER)
        with u.p.held(u.section(user),user):
            private=u.x.read(u.section(user),user,u.DOC)
        ok('same device scope',private.count(b'WRITE | 241 | /dev/null ')==1 and b'NOWRITE | 241 | /dev/null' not in private)
        ok('new software role only',u.z.KEY==u.j.key(1,cfg['attempt'],'software') and cfg['wrapper']==u.j.BASE)
    key,timeout=u.slot(doc,datetime.datetime.now(datetime.timezone.utc))
    ok('active duty',key==u.z.KEY and timeout==180)
    u.z.check_original(doc,ORDER,proof,PROOF,u.ENTRY)
    ok('mode',sys.argv[2:] in (['check'],['original']))
    if sys.argv[2:]==['check']:
        print('WAITING FOR SOLE FIXED CALL. NO SLOT CONSUMED')
        return
    state='one foreground call'
    result=u.on_shift(doc=doc,proof=proof,order_pin=ORDER,proof_pin=PROOF,self_pin=ISSUER)
    state='actual return'
    ok('end',result['key']==key and result['wrapper_exit']==result['actual_exit']==0 and
       result['files']==61 and result['bytes']==483194 and result['state']=='SOFTWARE_READ_BACK' and result['control'] is False)
    print('P12_DT_INSTALL_31B01 1',result['start'],result['end'],'outer=0 inner=0 verified software only')
if __name__=='__main__':
    try:main()
    except BaseException as exc:
        print('HOLD',state,type(exc).__name__,getattr(exc,'winerror',None))
        raise SystemExit(1)
