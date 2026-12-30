"""Post-return audit: only original PC records. No signal, retry, launch or live reader."""
from pathlib import Path
import ast,hashlib,sys,re,datetime as dt,json,traceback,stat
D=Path(__file__).resolve().parent
T=D.parents[7]
O=D.parents[2]
A=T/'cl_mainline_coord_resume_20261226/takeover'
G='81bf0e9501bbdd6714e5318fac73eb287397810269828217b165e7a444407fcf'
R='51b220d2e473390533d9ea7aa9c6b5558a7e810eb2644f7bd758834175567cf3'
F={"C7222":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py","0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"],"C7189":["cl131_post_seed2_tools/phase_b/ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C7506":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/SOFTWARE.tsv","739bc5174f019ff98cec82db701df716cb0fc18f7b8794310046a7271d745231"],"C7280":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py","a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"],"C7508":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/render_n.py","0cf906934ac7600696f2c0e66e3ae026d6e80deb363e34ddd862000024821790"],"C7510":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/journal_o.py","fec5087ba37ac9f7708d9480d4bfbb34eb30748d8aff65c06eec4a6eb72748dc"],"C7511":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/build_clean.py","35a34cd9e59418dc29ec47af1164df66fd25114ef6848b485cfef9798aa99c79"],"C7512":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/control_clean.py.in","ea0cb3483091aa88843ee9072bb1e82fa4ffe74f2b2cee6ab42554c7845482ab"],"C7513":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/tree_o.py","66b29606e13fe8ef9e352949302038fbb23d31151c5caf30f4845d2ad234fc61"],"C7514":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/pack_o.py","bfe9037f1777725bdfa8786680d9e976a6b060358a26ae5b3ae6218532e38076"],"C7515":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/install_ready/handoff_control_o.py","ee901361e691100edd0d123e46b36c27ed4b637f42783d56f38faeb440d76319"],"C7517":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/custody_o.py","9ab63a5cd959a02bfe53b51bde48b7f648ac83f4e69ee9f598c37ac3da375514"],"C7518":["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/private_o.py","6a54723a86b539edd8006df663a2c6f34fee65114ab665de5411e02724296314"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def raw(o):return json.dumps(o,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def now():return dt.datetime.now().astimezone().isoformat()
checks=[]
def eq(k,o,e):
    checks.append(dict(field=k,observed=o,expected=e))
    if type(e)!=type(o) or o!=e:raise ValueError(k)
def read(p,h):
    eq(p.name+' exact',p.resolve()==p,True)
    b=p.read_bytes()
    eq(p.name,sha(b),h)
    return b
def assignments(data):
    return {n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(data).body
            if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)
            and isinstance(n.value,ast.Constant)}
def guarded():
    me=Path(__file__)
    read(me,sys.argv[1])
    plan=read(D/'classify_exit.plan','9ddbbafd8f073f751cfd9526a532df3bc97d2a713c77edfb8946e4c6ac144c4b')
    ack=read(A/'CLAIMS_DT_CONTROL_ONCE_29Q_r4.txt',R).decode('utf-8-sig').splitlines()
    eq('approved hash',ack[1],'draft sha256 after fill: '+G)
    eq('approval',ack[-1],'RESULT: PASS')
    dispatch=read(A/'DT_CONTROL_ONCE_29Q_r4.md',G).decode('utf-8-sig')
    inputs={k:read(T/name,h) for k,(name,h) in F.items()}
    for k,(name,h) in F.items():
        eq('direct claim '+k,any(l.startswith(k+' | ') and l.endswith(' | '+h) for l in dispatch.splitlines()),True)
    sys.path.insert(0,str(O))
    import custody_o as x
    p=x.p;j=x.j;u=p.s.owner()
    eq('module paths',all(Path(m.__file__)==T/F[k][0] for m,k in [(x,'C7517'),(j,'C7510'),(p,'C7518')]),True)
    with p.chain(u) as (base,_):
        support=base.with_name(base.name+'_support')
        safe=support/'control_r4'
        old=safe/'records'
        with p.held(support,u),p.held(safe,u),p.held(old,u):
            rec=old/'class1'
            p.folder(rec,u)
            with p.held(rec,u):
                p.write(rec/'check.pre',p.jsonb(dict(at=now(),before=sha(me.read_bytes()),plan=plan.decode(),checks=checks)),u)
                note={}
                try:
                    local=json.loads(sys.stdin.buffer.read().decode('utf-8-sig'))
                    scan=re.compile(r'(?i)\b(?:sudo|ssh|del|rm|rmdir|remove-item|move-item|kill|copy-item|reboot|chmod|chown)\b|>\s*[^&]')
                    local['hits']=[[n,m.group()] for n,r in local['commands'] for m in scan.finditer(r)]
                    local['self_hits']=[m.group() for m in scan.finditer(me.read_text('utf8'))]
                    local['driver']=[sys.executable,'-IB','-X','utf8',*sys.argv]
                    p.write(rec/'scope.json',p.jsonb(local),u)
                    def get(path,name):return x.read(path,u,name)
                    cmd=get(base,'CONTROL_AND_RUN.sh')
                    vv=json.loads(get(safe,'verified.json'))
                    ctl=get(safe,'approved_control.json')
                    approved=json.loads(ctl)
                    bind=get(safe,'ordered_binding.json')
                    issue=get(base,'issued2.json')
                    reg=get(base,'registration2.json')
                    eq('actual wrapper',sha(get(base,'ssh_log.py')),j.BASE)
                    eq('issue',issue==j.wire(dict(key=j.key(2,'P12_DT_29P01','control-supervise'),release=G,
                       request=sha(cmd),wrapper=j.BASE,timeout=172800)),True)
                    eq('prior signed control',approved['grant'],G)
                    eq('control',sha(ctl),vv['control'])
                    eq('ordered command',cmd==get(safe,'reviewed_command.sh'),True)
                    eq('request',sha(cmd),vv['request'])
                    eq('registration',sha(reg),vv['registration'])
                    eq('ordered',raw(json.loads(reg)['binding'])==bind,True)
                    eq('registered request',json.loads(bind)['request'],sha(cmd))
                    eq('wrapper wait',get(base,'wait2.json')==raw(dict(outer=0)),True)
                    slot=base/'ssh_log'/j.serial(2)
                    with x.inherited(slot,u,True):
                        def field(name):
                            with x.inherited(slot/name,u,False):return (slot/name).read_bytes()
                        eq('CRLF',field('request.txt')==j.win(cmd),True)
                        m=json.loads(field('meta.json'))
                        so=field('stdout.txt');se=field('stderr.txt')
                    eq('sha',m['request_sha256'],sha(cmd))
                    eq('stdout binding',sha(so),m['stdout_sha256'])
                    eq('stderr binding',sha(se),m['stderr_sha256'])
                    eq('ordinal',m['n'],2);eq('site',m['host'],j.HOST);eq('known failed code',m['rc'],1)
                    oe=get(base,'outer2.err');oo=get(base,'outer2.out')
                    eq('nested error empty',se==b'',True)
                    note.update(start=m['start'],end=m['end'],rc=m['rc'],lengths=[len(v) for v in (so,se,oo,oe)])
                    eq('outer error',oe==b'',True)
                    expected=(so.decode('utf8','replace')+'\n[ssh_log] #2 host='+j.HOST+' rc=1\n').encode('utf8')
                    note['echo_only']=oo in (expected,j.win(expected))
                    note['stdout_shape']='EMPTY' if not so else 'OTHER'
                    if so:
                        try:
                            obj=json.loads(so)
                            if type(obj) is dict and set(obj)==set('terminal worker_exit stages sample_misses unmeasured failed_stages'.split()):
                                note['stdout_shape']='ADMIN'
                        except Exception:pass
                    # Parse the *stored* script and compare text. Do not execute any part.
                    cmd_s=cmd.decode('ascii')
                    common=assignments(inputs['C7513']);render=assignments(inputs['C7508'])
                    clean=assignments(inputs['C7512']);builder=assignments(inputs['C7511'])
                    eq('sentinel',builder['END'],'DT29O_CONTROL')
                    cfront=inputs['C7513']+b'\n'+inputs['C7512']
                    eq('control code',cmd.count(cfront),1)
                    head,tail=cmd_s.split(cfront.decode('ascii'))
                    py=render['PYTHON'];eq('interpreter',py,common['PY'])
                    def check(path,pin):return "printf '%s  %s\\n' "+pin+" "+path+" | sha256sum -c --status -\n"
                    eq('header',head==render['ENV']+'\n'+check(py,approved['interpreter'])+
                       py+" -IBS - <<'DT29O_CONTROL'\n",True)
                    eq('errexit','\nset -eu\n' in head,True)
                    expr,end=tail.split('\nraise SystemExit(control_main(PACKAGE))\nDT29O_CONTROL\n')
                    node=ast.parse(expr).body
                    eq('payload assignment',len(node)==1 and isinstance(node[0],ast.Assign) and
                        node[0].targets[0].id=='PACKAGE',True)
                    parts=ast.literal_eval(node[0].value)
                    eq('payload count',len(parts),4)
                    table,receipt,approved_in,header=(bytes.fromhex(b) for b in parts)
                    meta=json.loads(header)
                    eq('package header',raw(meta)==header,True)
                    eq('table',table==inputs['C7506'],True)
                    eq('receipt in request',sha(receipt),json.loads(bind)['software'])
                    eq('control in request',approved_in==ctl,True)
                    eq('metadata',meta,dict(control_pin=sha(ctl),python_pin=approved['interpreter'],grant=G,
                       generation=approved['generation'],install_pin=clean['INSTALL_PIN'],receipt_pin=sha(receipt),
                       row=json.loads(bind)['echo']['row']))
                    eq('clock under grant',all(meta['row'][3]<=int(dt.datetime.fromisoformat(m[k]).timestamp()*10**9)<meta['row'][4]
                                             for k in ('start','end')),True)
                    entry=py+' -IB -X utf8 '
                    target=end.splitlines()[1][len('exec '+entry):].split(' --supervise ')[0]
                    eq('sealed entry',target.endswith('/t5/'+render['REL']+'/launch_dense.py'),True)
                    def fixed_path(z):
                        if isinstance(z,ast.Constant) and type(z.value) is str:return z.value
                        if isinstance(z,ast.Name) and z.id in ('NEW','REL'):return common[z.id]
                        if isinstance(z,ast.BinOp) and isinstance(z.op,ast.Add):return fixed_path(z.left)+fixed_path(z.right)
                        raise ValueError('constant')
                    addr={n.targets[0].id:fixed_path(n.value) for n in ast.parse(inputs['C7513']).body
                          if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in ('ROOT','ENTRY')}
                    eq('entry address',target==addr['ROOT']+'/'+addr['ENTRY'],True)
                    eq('launch',end==check(target,sha(inputs['C7280']))+'exec '+entry+target+' --supervise '+sha(ctl)+'\n',True)
                    eq('silent writer',b'except BaseException:\n        return 1' in cfront,True)
                    eq('silent supervisor',b'except BaseException:\n        status=1' in inputs['C7280'],True)
                    note['completion']=False
                    eq('after',sha(me.read_bytes()),sys.argv[1])
                    p.write(rec/'check.post',p.jsonb(dict(at=now(),after=sha(me.read_bytes()),checks=checks,details=note)),u)
                    print('ADMIN MATCH',note['stdout_shape'],'STDERR_EMPTY','WRAPPER_ONLY' if note['echo_only'] else 'WRAPPER_EXTRA','STAGE_UNPROVEN')
                except BaseException:
                    p.write(rec/'check.post',p.jsonb(dict(at=now(),after=sha(me.read_bytes()),checks=checks,details=note,error=traceback.format_exc())),u)
                    raise
if __name__=='__main__':
    try:guarded()
    except BaseException as exc:
        print('STOP',type(exc).__name__,traceback.extract_tb(exc.__traceback__)[-1].lineno,len(checks))
        sys.exit(1)