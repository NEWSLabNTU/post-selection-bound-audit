"""PC only. Single authorized prior check, draft roles in original protected support.
No allocator, real request, observation, reservation, business or remote invocation.
"""
import contextlib, datetime as dt, hashlib, io, json, re, sys, traceback
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[7]
pins={
 "main": [
  "cl_mainline_coord_resume_20261226/takeover/DT_PREFIX_29Q.md",
  "0af655e67d23917e1fd081ff8a5885865db7bc3dfa10c89833f094c9724d1576"
 ],
 "adjacent": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_PREFIX_29Q.txt",
  "08173db019f200d227eac34f493d418a18cf8423bf12b2286c7f19d359f7ef58"
 ],
 "C7012": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C7013": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C7014": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C7015": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C7098": [
  "cl_mainline_coord_resume_20261226/takeover/DT_SW_INSTALL_29O.md",
  "4259d1817075a28480b5e0af5fbf1532636abf651e618f81556d1d4d66c7617b"
 ],
 "C7099": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DT_SW_INSTALL_29O.txt",
  "baaad26dd63c34362ba44c0be58c23e4def35f2808269430e91cd9466ce5802d"
 ],
 "C7171": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/HANDOFF_DT_PORT_29P.md",
  "df418aa55ae014cf6698e5940495888b66cb03bea182831eba834cd307cba152"
 ],
 "C7172": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/CLAIMS_HANDOFF_DT_PORT_29P.txt",
  "7ad100b27e17adc2c59f062b30f265ededc19261983482e4e85ba5fdc70a8ead"
 ],
 "C7219": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/binding_q.py",
  "f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2"
 ],
 "C7220": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/pid_q.py",
  "8a722ff54529bd9ae93b883638270e17a665052ce7ecc79a409e9c9d29ea6658"
 ],
 "C7221": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/observe_pid_q.py.in",
  "bc5b9424e6ac0d2edc79e7d291cb0c4e1de625115453169a90d156b9311900ca"
 ],
 "C7222": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py",
  "0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"
 ],
 "C7223": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/software_p.json",
  "60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c"
 ],
 "C7095": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "C7224": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "C7193": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_RUNWAY_29Q.md",
  "7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"
 ],
 "C7194": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_RUNWAY_29Q.txt",
  "96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
tz=dt.timezone(dt.timedelta(hours=8))
def now():return dt.datetime.now(tz)
stage='PAPERS'
state='NOT_CALLED'
checks=[]
def eq(k,a,b):
    checks.append(dict(check=k,observed=a,expected=b))
    if type(a)!=type(b) or a!=b: raise ValueError(k)
def live():
    moment=now()
    checks.append({'clock':moment.isoformat()})
    eq('period',dt.datetime(2026,12,29,22,26,tzinfo=tz)<=moment<dt.datetime(2026,12,30,0,26,tzinfo=tz),True)
def pre():
    eq('argc',len(sys.argv),2)
    eq('software.pre',sha(Path(__file__).read_bytes()),sys.argv[1])
    exe=T/'cl_mainline_coord_resume_20261226/takeover/p12_dt_runtime_29n/py312/Scripts/python.exe'
    eq('interpreter',Path(sys.executable)==exe,True)
    eq('mode',bool(sys.platform=='win32' and sys.version_info[:2]==(3,12) and __debug__
                   and sys.flags.isolated and sys.flags.utf8_mode and sys.dont_write_bytecode),True)
    cache={}
    def get(k):
        if k not in cache:
            f,h=pins[k]
            cache[k]=(T/f).read_bytes()
            eq(k,sha(cache[k]),h)
        return cache[k]
    for k,r in [('main','adjacent'),('C7098','C7099'),('C7171','C7172'),('C7193','C7194')]:
        lines=get(r).decode('utf-8-sig').splitlines()
        eq(k+'.tail',lines[-1],'RESULT: PASS')
        eq(k+'.pair',lines[1],'draft sha256 after fill: '+sha(get(k)))
        eq(k+'.adjacent',Path(pins[k][0]).parent==Path(pins[r][0]).parent,True)
    for k in pins:get(k)
    eq('papers',len(cache),19)
    scope=get('main').decode('utf-8-sig').split(chr(96)*3+'claims')[0]
    eq('authority',scope.split().count('P12_DT_29P01_PC_PRECHECK'),1)
    live()
    return get('main'),get('adjacent')
def draft(b,root,support):
    port=b.port
    def ref(path):return 'T5\\'+str(path.relative_to(T))
    executions=[(b.P/'port_p.py',b.ENTRY),(root/'ssh_log.py',b.WRAPPER),
                (port.O/'custody_o.py',port.pins['custody_o.py']),
                (port.O/'junction_o'/'fit_junction.py',port.pins['fit_junction.py'])]
    lines=['UNSIGNED PREPARATION ONLY. Not executable. No booking. No release.',
           b.CODE_LINE,b.SLOT_PREFIX+' <independent from> <independent until>',
           'DT29P_BIND <ordered binding sha256> <approved LF request sha256>',
           'DT29P_TARGET '+ref(root/'CONTROL_AND_RUN.sh'),
           'Final review page and generated receipt pending separate control.',
           ref(support/port.PAGE),ref(support/port.ACK),
           'Command after actual release only. Foreground only.',
           json.dumps([sys.executable,'-IB',str(root/'ssh_log.py'),port.j.HOST,'--script',
                       str(root/'CONTROL_AND_RUN.sh'),'--timeout',str(port.TIMEOUT)]),
           'Execution roles in supervisor, actual wrapper, custody lock and request rendering order.']
    for i,(path,h) in enumerate(executions,1):
        lines.append('C%d | exec | %s | %s'%(i,ref(path),h))
    lines+=['Frozen inputs for role checks. No additional access here.']
    for name,h in json.loads((b.P/'software_p.json').read_bytes()):
        lines.append('software | '+ref(T/name)+' | '+h)
    for name in ['prepared.json','ssh_log.py','INSTALL_29O.sh','issued1.json','registration1.json',
                 'wait1.json','retained1.json','outer1.err']:
        lines.append('prior only | '+ref(root/name))
    for name in ['issued2.json','CONTROL_AND_RUN.sh','registration2.json','outer2.out','outer2.err',
                 'wait2.json','retained2.json','unresolved2.json']:
        lines.append('business exclusive write only under separate release | '+ref(root/name))
    for n in (1,2):
        for name in sorted(port.j.FILES):
            lines.append(('prior audit read' if n==1 else 'new audit write/read')+' | '+ref(root/'ssh_log'/port.j.serial(n)/name))
    lines+=['read then append on issue only | '+ref(root/'ssh_log'/'index.jsonl'),
            'Independent runtime witness and six-object reconciliation require their own grants.',
            'Not a final access page. Do not issue from this draft.']
    return ('\n'.join(lines)+'\n').encode('utf-8')
def run(out,err):
    global stage,state
    doc,proof=pre()
    stage='SOFTWARE'
    sys.path.insert(0,str(D))
    import binding_q as b
    eq('code origin',Path(b.__file__)==D/'binding_q.py',True)
    eq('code pin',sha(Path(b.__file__).read_bytes()),pins['C7219'][1])
    eq('roles',len(b.port.pins),25)
    b.port.z.flags()
    stage='PROTECTION'
    p,x=b.port.p,b.port.x
    user=p.s.owner()
    with p.chain(user) as (origin,seq):
        support=origin.with_name(origin.name+'_support')
        with p.held(support,user):
            base=support/'prefix_29q'
            with x.locked() as (root,account):
                eq('owner',origin==root and user==account,True)
                p.folder(base,user)
                with p.held(base,user):p.folder(base/'records',user)
            with p.held(base,user),p.held(base/'records',user):
                rec=base/'records'
                plan=dict(scope='PC owner only. Read prior via bound entry once. Prepare draft only.',
                          expected=['P12_DT_29P01_PC_PRECHECK','PREFIX_CONFIRMED_AT_CHECK_ONLY'],
                          source=pins,cmd=[sys.executable,'-IB','-X','utf8',*sys.argv],
                          exclusions='No private review of actual control, issue, observation, station or study.',
                          no_retry=True,script=sys.argv[1],checks=checks)
                plan['roles']={'main,adjacent':'premise 1 dispatch and expiry','C7012-C7015':'premise 1 authority',
                  'C7098,C7099,C7171,C7172':'premise 1 installed prefix and port',
                  'C7219-C7224,C7095':'premise 1/2 authenticated reader and draft roles',
                  'C7193,C7194':'background source order','interpreter and driver':'tools'}
                plan['commands']=['read scoped dispatch and receipt, verify exact public digests',
                  'create ordinary driver only in step_q',
                  'load protected owner support, initial admin records only via binding_q.prior_only',
                  'write unsigned annex draft in original protected support only']
                plan['scan']={'source':'Codex current PC precheck including this exact invocation. No SSH.',
                  'hits':[(i,m.group()) for i,v in enumerate([*plan['commands'],' '.join(plan['cmd'])],1)
                          for m in re.finditer(r'(?i)\b(?:rm|del|rmdir|remove-item|move-item|kill|ssh|scp|sudo|chmod|chown|taskkill|format-volume)\b',v)],
                  'excluded':'Historical 29Q command scope already reviewed separately. Read-only tools and bound modules run by design.'}
                p.write(rec/'prefix.pre',p.jsonb(plan),user)
                try:
                    stage='WINDOW'
                    live()
                    stage='PRIOR'
                    state='CALLED'
                    result=b.prior_only(doc=doc,proof=proof,order_pin=pins['main'][1],proof_pin=pins['adjacent'][1])
                    eq('prior',result,tuple(plan['expected']))
                    state='CONFIRMED'
                    stage='ANNEX'
                    live()
                    with x.locked() as (root,account):
                        eq('same owner',origin==root and user==account,True)
                        material=draft(b,root,support)
                        target=base/'ACCESS_29P_UNISSUED.draft'
                        p.write(target,material,user)
                        with p.held(target,user,False):
                            eq('draft retained',sha(target.read_bytes()),sha(material))
                    eq('software.post',sha(Path(__file__).read_bytes()),sys.argv[1])
                    stage='COMPLETE'
                except BaseException:
                    traceback.print_exc(file=err)
                    raise
                finally:
                    p.write(rec/'prefix.post',p.jsonb(dict(at=now().isoformat(),stage=stage,
                        state=state,checks=checks,script_after=sha(Path(__file__).read_bytes()),
                        stdout=out.getvalue(),stderr=err.getvalue())),user)
def main():
    out,err=io.StringIO(),io.StringIO()
    try:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(err):
            run(out,err)
    except BaseException:
        print('STOP',stage,state)
        return 1
    print('PREFIX_CONFIRMED_AT_CHECK_ONLY DRAFT_ONLY')
    return 0
if __name__=='__main__':sys.exit(main())
