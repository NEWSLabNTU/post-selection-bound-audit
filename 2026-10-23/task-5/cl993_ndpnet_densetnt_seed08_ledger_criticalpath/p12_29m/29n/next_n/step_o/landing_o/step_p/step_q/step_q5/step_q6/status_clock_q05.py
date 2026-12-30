"""Original holder local metadata query, no issue or remote entry."""
from pathlib import Path
import datetime,sys,hashlib,contextlib,io
D=Path(__file__).resolve().parent
T=D.parents[9]
W=D.parent/'work'
A=T/'cl_mainline_coord_resume_20261226/takeover'
def checked(p,h):
    if p.resolve(strict=True)!=p or hashlib.sha256(p.read_bytes()).hexdigest()!=h:raise ValueError('binding')
def present(path):
    try:path.lstat()
    except FileNotFoundError:return False
    return True
def inspect():
    if not (__debug__ and sys.flags.isolated and sys.dont_write_bytecode and sys.flags.utf8_mode and Path.cwd()==T):raise ValueError('runtime')
    checked(Path(__file__),sys.argv[1])
    checked(D/'STATUS_CLOCK_PLAN.txt','a973e2f4f9344aba59cc0e19c8dd030bd0b425e2ac6b1b7bb9ea6ceb591f8f57')
    f=A/'CLAIMS_DT_BUSINESS_29Q05_r4.txt'
    checked(f,'926a4e6d7600ec179f852aba16d20135056c20248257323ea13a9b213e2ea448')
    rows=f.read_text('utf-8-sig').splitlines()
    g='56bbe259862225c2af0586274c520480995871da36b3bda67b0c83f7eb9f4a81'
    if rows[1]!='draft sha256 after fill: '+g or rows[-1]!='RESULT: PASS':raise ValueError('origin')
    checked(A/'DT_BUSINESS_29Q05_r4.md',g)
    for name,pin in [["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],["cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/custody_o.py","637d2c66f960b553b9ea70336f37562cdcc80482c78060c4c496b62dd5f90705"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/private_o.py","5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/seal_o.py","9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88"],["cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/step_q5/work/journal_o.py","7241c35ee97e1f6dfd314519cc8091292e636420685905f3a65b4fe51b1e432b"]]:
        checked(T/name,pin)
    sys.path.insert(0,str(W))
    import custody_o as x
    p=x.p
    if p.T!=T or p.D!=W or x.j.DOMAIN!=p.PORT or p.PORT!='P12_DT_29Q_AUDIT05':raise ValueError('role')
    user=p.s.owner()
    with p.chain(user) as (root,_):
        section=root.with_name(root.name+'_support')
        with p.held(section,user),p.held(root/'prepared.json',user,False):
            if root.parent!=W or section.parent!=W:raise ValueError('parent')
            keys=['issued2.json','registration2.json','CONTROL_AND_RUN.sh','outer2.out','outer2.err','wait2.json','unresolved2.json','retained2.json']
            current=[present(root/k) for k in keys]
            log=present(root/'ssh_log'/x.j.serial(2))
            existing=[present(root/f) for f in ('issued1.json','registration1.json','wait1.json','retained1.json')]
            prepared=[present(section/f) for f in ('DT_CONTROL_ACCESS_Q5_r3.md','CLAIMS_DT_CONTROL_ACCESS_Q5_r3.txt','d3')]
            now=datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(timespec='seconds')
    return now,existing,prepared,current,log
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        now,prev,review,markers,journal=inspect()
except BaseException as exc:
    print('LOCAL ONLY unavailable or held',type(exc).__name__)
    raise SystemExit(1)
print(now,'original domain + identity + nonexclusive check held observed True expected True')
print('software prefix presence observed',prev,'reference',[True]*4)
print('r3 annex,receipt,stage',review,'prepared reference',[True]*3)
print('issue,registration,script,outer-out,outer-err,wait,unresolved,retained',markers,'unused reference',[False]*8)
print('slot 2 wrapper folder observed',journal,'unused reference False')
print('unused no attempt' if all(prev) and not any(markers) and not journal else 'retain for separate review')