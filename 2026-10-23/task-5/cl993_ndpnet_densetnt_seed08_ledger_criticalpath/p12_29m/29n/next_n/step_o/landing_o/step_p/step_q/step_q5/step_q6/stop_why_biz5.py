"""Read only this pre-issue v6 record, no supervisor, launcher, reviewer or SSH call."""
import sys, json, hashlib, re, io, contextlib
from pathlib import Path
D=Path(__file__).resolve().parent
W=D.parent/'work'
def sha(f):return hashlib.sha256(f.read_bytes()).hexdigest()
def main():
    assert __debug__ and sys.flags.isolated and sys.dont_write_bytecode
    assert sha(Path(__file__))==sys.argv[1]
    assert sha(W/'private_o.py')=='5480049a80040ffd4ac63eb949f7df22c735a55db87ff2945c9653cc7bcd39a5' and sha(W/'seal_o.py')=='9e6d534492aeab70fac854333e3e9a9f8e730ae0f329571e62719c35c0a1fe88'
    sys.path.insert(0,str(W))
    import private_o as p
    user=p.s.owner()
    root=p.private_root(user)
    support=root.with_name(root.name+'_support')
    safe=support/'d2'
    rec=safe/'records'
    with p.held(support,user),p.held(safe,user),p.held(rec,user):
        def read(name):
            with p.held(rec/name,user,False):return (rec/name).read_bytes()
        out=json.loads(read('driver.post'))
        code=read('v6.exit')
        report=read('v6.out').decode('utf8','replace').splitlines()
        err=read('v6.err').decode('utf8','replace').splitlines()
        last=out['stderr'].splitlines()[-1]
        allowed={'ValueError: '+s for s in ('v6','v6-access','v6-receipt','before','unused')}
        valid=out['stage']=='V6' and out['after']=='f6f7f6890176f244feac01eb2d7ed7ca159cdd05b9b90d5f6a5169683f885b3f' and last in allowed
        proof=['driver stage V6 and unchanged',valid,last if last in allowed else 'other',
               int(code) if code.isdigit() else 'other',len(report),len(err)]
        marker=['issued2.json','registration2.json','CONTROL_AND_RUN.sh','wait2.json','retained2.json','unresolved2.json']
        with p.held(root,user):
            before=[(root/n).exists() for n in marker]+[(rec/'receipt.intent').exists()]
        proof.append(['any local admission marker',any(before)])
        roles={'C01':'dedicated wrapper','C02':'request','C03':'local caller','C04':'access assembly',
               'C05':'binding','C06':'signed order','C07':'signed receipt','C08':'anchor','C09':'control',
               'C10':'plan','C11':'software inventory','C12':'software issuer'}
        known=set('C7014 C7012 C7013 C7015 C7296 C7297 C7691 C7692 C7795 C7796 C7828 C7829 C7790 C7763 C7783 C7784 C7791 C7761 C7762 C7700 C7701 C7106 C7189 C7839 C7840 C7841 C7286 C7287 C7171 C7172 C7186 C7187 C7842 C7843 C7844 C7845 C7846 C7847 C7848 C7849 C7850 C7851 C7852 C7853 C7854 C7855 C7856 C7857 C7858 C7859 C7860 C7861 C7862 C7863 C7864 C7865 C7866 C7867 C7868 C7870 C7871'.split()) | set(roles)
        patterns='REFUSE REFUSED BAD superseded SUPERSEDED ALL CLEAR ERROR access_gate Access denied wrong outside forbidden rule MISSING FAILED EACCES PASS FAIL FLAGS CHECKED SUMMARY MATCH protected-looking path gate unsafe no missing folder conflict claim citation uncovered unbound invalid entries newer FAILED line NOT FOUND unresolved roles unused PermissionError FileNotFoundError UnicodeDecodeError ValueError RuntimeError mismatch stale duplicate role skip skipped unrecognized malformed receipt refused STOP'.split()
        names=set('OWNER_1308_20261226.txt DISPATCH_CHECK_DISCIPLINE_v4.md REVIEW_RELEASE_07.tsv owner_primary29h.json P12_AUDIT_29O.md CLAIMS_P12_AUDIT_29O.txt P12_CALL_FIX_29Q5.md CLAIMS_P12_CALL_FIX_29Q5.txt P12_REAL_ADMISSION_29Q6.md CLAIMS_P12_REAL_ADMISSION_29Q6.txt DT_REINSTALL_29Q5_r5.md CLAIMS_DT_REINSTALL_29Q5_r5.txt control.json software.json software_checks.txt PLAN_Q5.txt patch_q5.py HANDOFF_P12_29Q5_r2.md CLAIMS_HANDOFF_P12_29Q5_r2.txt meta.json stdout.txt combined_29p.sh ssh_log.py HANDOFF_DT_Q6.md CLAIMS_HANDOFF_DT_Q6.txt dt_book_29q5.txt HANDOFF_DT_PRECHECK_29Q.md CLAIMS_HANDOFF_DT_PRECHECK_29Q.txt HANDOFF_DT_PORT_29P.md CLAIMS_HANDOFF_DT_PORT_29P.txt P12_WOMD_29A_EVIDENCE.md CLAIMS_P12_WOMD_29A_EVIDENCE.txt dt_book_29q5.py receive.py binding_q.py port_p.py fit_junction.py dense_ready.py dt_terms_q.py startup_room.py finite_29q.py desk_o.py preflight_o.py run_approved.py foreground_29n.py joint_budget.py launch_dense.py render_n.py journal_o.py build_clean.py control_clean.py.in tree_o.py pack_o.py handoff_control_o.py custody_o.py private_o.py contact_o.py seal_o.py dt_reservation_29q5.json software_p.json CLAIMS_DT_BUSINESS_29Q05.txt scope_biz5.py operate_biz5.py SOFTWARE.tsv gate_all.py commit_gate.py'.split())
        for index,line in enumerate(report+err,1):
            line=line.strip()
            if not line or re.search(r'\bMATCH$',line):continue
            toks=re.findall(r'(?:[A-Za-z0-9_-]+\.)+(?:py|md|txt|json|tsv|in)|[A-Za-z0-9_-]+',line)
            tags=[t for t in toks if t in known or t in patterns or t in names or re.fullmatch(r'P[1-9][0-9]?',t)]
            nums=re.findall(r'(?:line |entries=|refusals=|line=|^L|^\[)([0-9]{1,4})\b',line)
            if tags or nums:proof.append((index,tags,nums))
        return proof
try:
    with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
        result=main()
except BaseException as exc:
    print('DIAGNOSIS UNKNOWN',type(exc).__name__)
    sys.exit(1)
print(json.dumps(result,ensure_ascii=True))