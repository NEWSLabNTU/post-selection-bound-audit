"""Local derivation only. No grant, current claim, private attachment or invocation."""
from pathlib import Path
from hashlib import sha256
import sys,json
D=Path(__file__).resolve().parent
if sha256((D/'build_software_q5.py').read_bytes()).hexdigest()!='c47c5e51c13ae3334b8876fe6685841a799d675e7218de5e8cd5b82e376da861':raise ValueError('constructor')
sys.path.insert(0,str(D))
import build_software_q5 as sw
from build_software_q5 import T,P,eq,sha,put,old,key,load,derive,packed
eq('loader',Path(sw.__file__)==D/'build_software_q5.py',True)
eq('control build',sha(Path(__file__).read_bytes()),sys.argv[1])
a=json.loads(load(D/'records/software.json','2ead6c5ce498fcbca90bd1654bfef45c5fed113b5120bf932fe88b352e9746db'))
out=a['files']
for role,(rel,h) in out.items():load(P/rel,h)
for path in ('ready2','junction_o','landing_o','landing_o/step_p','landing_o/step_p/step_q'):(P/path).mkdir()
def update(name,folder,changes):
    return derive(name,folder+'/'+name,changes,out)
def dep(name):
    return key(name),out[name][1]
attempt=('P12_DT_INSTALL_29O01',a['attempt'])
domain=('P12_DT_29O_AUDIT01',a['domain'])
run=('P12_DT_29P01','P12_DT_29Q05')
root=('P12_DT_29O01','P12_DT_29Q05')
script=('INSTALL_29O.sh','INSTALL_29Q5.sh')
tag=('DT29P_','DT29Q5_')
cmd=('5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b',a['request'])
size=('418877',str(a['software']))
var='variant'
ir='install_ready'
lp='landing_o/step_p'
lq=lp+'/step_q'
update('render_n.py',var,[dep('launch_dense.py')])
update('REQUEST_DENSE_ENTRY_29N.json',var,[dep('launch_dense.py')])
update('control_clean.py.in',ir,[cmd,size])
update('build_clean.py',ir,[dep(k) for k in ('pack_o.py','render_n.py','control_clean.py.in')]+[
      ("D.parent/'render_n.py'","D/'variant'/'render_n.py'"),
      ("D.parent/'SOFTWARE.tsv'","D/'variant'/'SOFTWARE.tsv'"),
      ("D.parent/'launch_dense.py'","D/'variant'/'launch_dense.py'"),
      ('[str(D),str(D.parent)]',"[str(D),str(D/'variant')]"),('DT29O_CONTROL','DT29Q5_CONTROL')])
historical="ORDER='"+key('DT_SW_INSTALL_29O.md')+"'\nPROOF='"+key('CLAIMS_DT_SW_INSTALL_29O.txt')+"'\n"
bound=r'''ORDER=PROOF=None
SW_ISSUER='0e66af9f5c2159a95045f9e3e53e34745c1221a219115bdb3b2e034def98668e'
def bind_signed_install(*,doc,proof,order_pin,proof_pin):
    """Bind the separately authenticated current installation in a fresh process.
    Not a call to the issuing entry. The signed interval is parsed as history here.
    Actual issue time is checked by the installer and the unique original journal.
    """
    global ORDER,PROOF
    check(ORDER is PROOF is None,'single-binding')
    bind(D/'issue_o_r2.py',SW_ISSUER)
    import issue_o_r2 as sw
    check(Path(sw.__file__)==D/'issue_o_r2.py' and sw.j is j and sw.ENTRY==ENTRY,'issuer')
    sw.z.check_original(doc,order_pin,proof,proof_pin,ENTRY)
    text=doc.decode('utf-8-sig')
    check(SW_ISSUER in text,'issuer-pin')
    rows=[s.split() for s in text.split(chr(96)*3+'claims',1)[0].splitlines()
          if s.strip().startswith('DT29Q5_SW_SLOT ')]
    check(len(rows)==1 and len(rows[0])>=7,'install-slot')
    parts=rows[0]
    check(parts[:5]==['DT29Q5_SW_SLOT','P12_DT_INSTALL_29Q05','P12_DT_29Q_AUDIT05','1','180'],'install-role')
    check(all(sw.re.fullmatch(r'\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d\+08:00',s) for s in parts[5:7])
          and all(sw.re.fullmatch(r'(?:\[C\d+\])+[。.]?',s) for s in parts[7:]),'signed-interval')
    check(sw.datetime.fromisoformat(parts[5])<sw.datetime.fromisoformat(parts[6]),'interval')
    ORDER,PROOF=order_pin,proof_pin
'''
update('handoff_control_o.py',ir,[dep(k) for k in ('build_clean.py','journal_o.py','contact_o.py')]+[
       (historical,bound),attempt,
       ('    check(all(type(v) is bytes for v in (issued,',
        "    check(j.digest(ORDER) and j.digest(PROOF),'unbound-install')\n    check(all(type(v) is bytes for v in (issued,")])
update('dense_ready.py','ready2',[dep('handoff_control_o.py'),dep('REQUEST_DENSE_ENTRY_29N.json'),attempt,
       ('N=D.parent.parent',"N=D.parent/'variant'"),('T=D.parents[5]','T=D.parents[10]')])
update('startup_room.py','ready2',[])
update('fit_junction.py','junction_o',[dep('dense_ready.py')])
update('held_exit.py','landing_o',[attempt,domain])
update('readout_p.py.in',lp,[root,run])
licensed=json.loads(old('software_p.json'))
current=[]
for i,(v,h) in enumerate(licensed):
    name=Path(v).name
    eq('role '+str(i),sw.src[name]==[v,h],True)
    if i<6:
        current.append([v,h])
    else:
        rel,pin=out[name]
        current.append([(P/rel).relative_to(T).as_posix(),pin])
eq('software manifest',len(current),25)
eq('unchanged common',current[:6]==licensed[:6],True)
eq('fresh local',all((P in (T/v).parents) for v,h in current[6:]),True)
man=lp+'/software_p.json'
out['software_p.json']=[man,put(P/man,packed(current))]
project=r'''class DiagnosticStop(ValueError):
    """Terminal failure only. Never treat this exception as a receipt or retry."""
    def __init__(self,phase,category):
        super().__init__('terminal-failure')
        self.phase=phase
        self.category=category

def _projection(raw_index,raw_error,request,outer):
    # Only after unchanged x.after has validated the two requests and raw hashes
    # through j.logs and stopped on the second non-zero exit.
    need(type(outer) is int and outer==0 and type(raw_error) is type(raw_index) is bytes,'wrapper')
    rows=raw_index.splitlines(keepends=True)
    need(len(rows)==2,'sequence')
    prev,rec=(json.loads(row) for row in rows)
    for n,obj,row in zip((1,2),(prev,rec),rows,strict=True):
        need(type(obj) is dict and set(obj)==set('n host start end rc request_sha256 stdout_sha256 stderr_sha256'.split())
             and row==j.win((json.dumps(obj)+'\n').encode()) and type(obj['n']) is int and obj['n']==n
             and obj['host']==j.HOST and type(obj['rc']) is int and obj['rc']==n-1,'sequence')
    need(prev['request_sha256']==j.PIN and prev['stderr_sha256']==sha(b'')
         and rec['request_sha256']==sha(request)!=j.PIN and rec['stdout_sha256']==sha(b''),'binding')
    need(len(raw_error)<=128,'bytes')
    msg=json.loads(raw_error)
    need(type(msg) is dict and set(msg)=={'phase','category'}
         and type(msg['phase']) is type(msg['category']) is str,'fields')
    phase,category=msg['phase'],msg['category']
    need((phase in dt.e._PHASES and category in dt.e._CATEGORIES) or
         (phase=='supervisor' and category in ('unverified','unclaimed')),'enum')
    line=j.wire(msg)+b'\n'
    need(raw_error in (line,j.win(line)) and rec['stderr_sha256']==sha(line),'whole-frame')
    return phase,category

'''
end=r'''        try:
            local,last=x.after(root,user,number=2,outer=result.returncode)
        except ValueError as stopped:
            if stopped.args!=('inner-exit',):raise
            # No second remote call. Preserve the failure in full. Recheck only this
            # fresh, private PC wrapper index under the original lock. No old domain.
            try:
                index_path=root/'ssh_log'/'index.jsonl'
                with x.inherited(index_path,user,False):
                    brief=_projection(index_path.read_bytes(),result.stderr,cmd,result.returncode)
            except Exception:
                brief=('supervisor','unverified')
            raise DiagnosticStop(*brief) from stopped'''
update('port_p.py',lp,[dep('software_p.json'),domain,run,script,tag,
     ('T=D.parents[6]','T=D.parents[11]'),('DT_CONTROL_ACCESS_P.','DT_CONTROL_ACCESS_Q5.'),
     ('def _locked(root,user,terms,release,bounds):',project+'def _locked(root,user,terms,release,bounds):'),
     ('        local,last=x.after(root,user,number=2,outer=result.returncode)',end)])
prefix="require(port.dt.bridge.ORDER=='"+key('DT_SW_INSTALL_29O.md')+"' and\n        port.dt.bridge.PROOF=='"+key('CLAIMS_DT_SW_INSTALL_29O.txt')+"','install-prefix')"
newprefix="""require(port.dt.bridge.ORDER is port.dt.bridge.PROOF is None,'fresh-process')
bind_signed_install=port.dt.bridge.bind_signed_install
DiagnosticStop=port.DiagnosticStop"""
update('binding_q.py',lq,[dep('port_p.py'),dep('software_p.json'),domain,run,tag,
     (prefix,newprefix),('existing, unchanged 29P entry','fresh Q5 entry'),
     ('7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e','6d0ca2a492a3561186763e9d3ab81a81d1d484f99334a4ed5b591de4a58208ce'),
     ('96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84','3e8612965c34cdca2fb227c416d2951e0e936d7fa96e7d687addc16db32ccb29')])
update('dt_terms_q.py',lq,[dep('port_p.py'),dep('software_p.json')])
# Bind every produced file. There is no reference to a real journal or a slot.
status=dict(files=out,attempt=run[1],software=a['attempt'],audit=a['domain'],roles=current)
print('CONTROL-CANDIDATE',put(D/'records/control.json',packed(status)))
print('NO AUTHORIZATION, NO REMOTE COMMAND, NO PRIVATE SETUP')
