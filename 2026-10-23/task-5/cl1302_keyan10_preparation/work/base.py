"""PC evidence and draft utilities. No data or target imports."""
from pathlib import Path
import sys,csv,hashlib,re,io,difflib,ast,json
E=Path(__file__).resolve().parents[1]
T=E.parent
D=T/'cl1301_keyan10_mainlines'
sys.path[:0]=[str(D),str(D/'work')]
from sources import identify,links,lines,doc,row,direct,sha,children
from more import cr,old
def put(name,content):
    p=E/name
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(content.encode('utf8') if isinstance(content,str) else content)
def table(name,rows):
    s=io.StringIO()
    w=csv.writer(s,delimiter='\t',lineterminator='\n')
    for i,r in enumerate(rows):
        if i==0:n=len(r)
        if len(r)!=n:raise ValueError((n,i,r))
        w.writerow(r)
    put(name,s.getvalue())
def register(prefix,seq,folder=E,start=1):
    for i,n in enumerate(seq.split(),start):direct(prefix+str(i).zfill(2),folder/n)
def delta(a,b,n):
    return ''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile='a/'+n,tofile='b/'+n))
def once(s,a,b):
    if s.count(a)!=1: raise ValueError(a)
    return s.replace(a,b)
register("X","auto/QUOTED.tsv auto/display.py auto/CLAIMS_FORM_CL1302_AUTOBOT.txt auto/CLAIMS_FORM_CL1302_AUTOBOT_r2.txt auto/FORM_CL1302_AUTOBOT_r3.md auto/CLAIMS_FORM_CL1302_AUTOBOT_r3.txt",start=12)
direct("G00",E/'OWNER_CL1302.txt','cfeb307b6447c2a39d04cbacc21898a1f5f1bac69bf9de6510eba3c14348153e')
register("G","SUMMARY_CL1301_r2.md INDEX_CL1301.tsv CLAIMS_SUMMARY_CL1301_r2.txt autobot/SCALE.tsv autobot/ARMS.tsv autobot/ENVIRONMENT.tsv site/CLAUSES.tsv dense/PRODUCERS.tsv dense/ESTIMATE.tsv ndp/CHECKLIST.tsv wf142/FILES.tsv wf142/ATTEMPTS.tsv wf142/COVERAGE.tsv mtr/REVIEW_PLAN.tsv mtr/STATUS.tsv",D)
for i,n in enumerate((62,53,57,76,51,52),16):
    _,h,p=row('A21',n).split()
    direct('G%02d'%i,identify('A25').parents[1]/p.split('code_r3/')[1],h)
register("G","work/base.py work/compile.py RULINGS_CL1302.tsv",start=22)
for tag,num in [('W15','08'),('W16','11'),('W17','12'),('W18','13')]:direct(tag,*children(identify('N10'))[num])
direct('W19',*children(identify('V01'))['04'])
direct('W20',identify('J03').with_name('ledger.py'),'5c902d953522e011a8abc7fc709ad70ee99e5627b207e99a5cd9a58bda0504e4')
direct('W21',identify('J04').with_name('primitives.py'),'dc1d4e3e00c6c16630af6f109266d9063ad707f03efe3262d1db48801ecf7bbb')
register('W','womd/QUOTED.tsv',start=14)
register('W','womd/BINDINGS.tsv womd/reader/r9_input.py womd/reader/FLOW.tsv womd/quote.py',start=22)
register('Y','site/SIGN_CL1302_CUSTODY_r2.md site/SERVICE_CL1302_r2.md site/CLAIMS_SIGN_CL1302_CUSTODY_r2.txt site/CLAIMS_SERVICE_CL1302_r2.txt',start=23)
register("Y","site/lookup.py site/LOOKUP.tsv",start=21)
for tag,n in [('G25','06'),('G26','07')]:direct(tag,*children(identify('B09'))[n])
for tag,n in [('Y13',7),('Y14',2)]:
    h,member=row('B21',n).split()
    direct(tag,identify('B19').parents[1]/member,h)
register("Y","site/rebind.py site/CODE43_r2.tsv site/realbind_fields.tsv site/MANIFEST_REVIEW_ONLY.txt site/b/launch/blindfit_launch.sh site/b/cl449/realbind.py",start=15)
register("X","auto/pair.py auto/policy.py auto/bounds.py auto/independent.py auto/INPUTS.tsv auto/ACCEPT.tsv auto/BUDGET.tsv auto/sizes.py auto/observe.py auto/FORM_CL1302_AUTOBOT.md auto/DESIGN_MENU_20261215.md")
register("Y","site/change.py site/B.diff site/REBIND.tsv site/CHANGES.tsv site/b/outer_wait93_r3.py site/b/launch241.py site/b/cl449/supervisor.py site/b/custody.py site/CONDITIONS.tsv site/SIGN_CL1302_CUSTODY.md site/O4.diff site/SERVICE_CL1302.md")
register("Z","wf142/derive.py wf142/CHANGES.diff wf142/FILES.tsv wf142/CALLS.tsv wf142/r3/host142/phase.py wf142/r3/host142/forward142.py wf142/r3/apply/bridge.py wf142/r3/host142/apply_session.py wf142/STATIC.tsv wf142/REVIEW_CL1302_142.md wf142/r3/code/control04.py")
direct("Z12",T/"cl788_wayformer_ledger_stage_b/code/project_r2.py","a9acbaafcb6ff716f1a30e249df312608f829e6e964702b0a14affcb278a3b07")
direct("Z13",identify("F75").with_name("census.py"),"234fa360f038d179edc3db52f9e777ad5d40bfa3bb1b17ebd4fcbd508ed58635")
direct("Z14",identify("F48").with_name("handoff.py"),"cee9800ec3db3eb9150eeaf6702beef02864cfd2bdf4e9c2c10f38f0f7bd2e66")
direct("Z15",identify("B19").with_name("inputs.py"),"9c1414183e27af43bdb50461a49aac8eaa784dcd03d6cc9e644aac72e4a65af9")
register("Z","host142/phase.py apply/bridge.py host142/forward142.py",D/"wf142/r2",16)
register("Z","wf142/REQUIREMENTS.tsv wf142/BRANCHES.tsv wf142/MODULES.tsv",start=19)
register("W","womd/history.py womd/SEARCH.tsv womd/ENDS.tsv womd/NEED.tsv womd/reader.py womd/reader.diff womd/reader/main_candidate_r2.py womd/reader/k6_audit.py womd/K6.tsv womd/SIGN_CL1302_DENSE.md womd/REVIEW_CL1302_NDP.md womd/ENV.tsv womd/reader/reader_r2.py")
register("V","mtr/HANDLING.tsv PENDING_CL1302.tsv TALLY.tsv work/verify.py work/package.py site/CLAIMS_SIGN_CL1302_CUSTODY.txt site/CLAIMS_SERVICE_CL1302.txt auto/CLAIMS_DESIGN_MENU_20261215.txt auto/CLAIMS_FORM_CL1302_AUTOBOT.txt womd/CLAIMS_SIGN_CL1302_DENSE.txt womd/CLAIMS_REVIEW_CL1302_NDP.txt wf142/CLAIMS_REVIEW_CL1302_142.txt", start=70)
register("V","CLAIMS_HANDOFF_CL1300_KEYAN_10.txt THREAD_LOOKUP_CL1300.tsv",identify('H00').parent,82)
register("V","work/gate_REVIEW_CL1302_142.txt auto/INDEX_AUTO_CL1302.tsv site/INDEX_SITE_CL1302.tsv work/checked.tsv",start=84)
register("V","ENV_CL1302.tsv",start=88)
direct("V89",E/"work/gate_SUMMARY_CL1302.txt","2156ef050903fe8c0267de2e89f308e195697cb9ab6c29ef966803d94cea00fe")
