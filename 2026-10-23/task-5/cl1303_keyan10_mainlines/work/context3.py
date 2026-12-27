"""Local, authorized documentary inputs only. No target imports."""
import sys,datetime
from pathlib import Path
F=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(F.parent/'cl1302_keyan10_preparation/work'))
from base import *
def out(n,s):
    p=F/n
    p.parent.mkdir(parents=True,exist_ok=True)
    with p.open('xb') as f:f.write(s.encode('utf8') if isinstance(s,str) else s)
def tab(n,rows):
    b=io.StringIO()
    w=csv.writer(b,delimiter='\t',lineterminator='\n')
    for i,r in enumerate(rows):
        if not i:size=len(r)
        assert size==len(r),(n,i,r)
        w.writerow(r)
    out(n,b.getvalue())
def readtsv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter='\t'))
def show(k,a=1,b=None,size=800):
    print(k,identify(k).relative_to(T))
    for i,l in enumerate(doc(k),1):
        if i>=a and (b is None or i<=b) and l:print(i,l[:size])
def grep(k,rx,n=12,size=136):
    print(k,identify(k).name)
    print(*[str(i)+' '+l[:size] for i,l in enumerate(doc(k),1) if re.search(rx,l,re.I)][:n],sep='\n')
def bind(k,rel,h=None):direct(k,F/rel,h)
def pack(prefix,names,start=1):
    register(prefix,names,F,start)
def data(k):
    return json.loads(identify(k).read_text('utf-8-sig'))
def hold(p,h):
    assert sha(p)==h,p
    return p
bind('I00','OWNER_CL1303.txt','066c8986bc2cbfac6aec2be5a727f1693d5fb8b0066495d6a3d60b4b7284aea9')
bind('I01','work/MEMO.md','606c504a07ba05349765eea248754a378bedf10941e30e835cea3ba094e05631')
pack('I','work/LEDGER.txt RULINGS_CL1303.tsv work/context3.py work/render.py',2)
register("I","INDEX_CL1302.tsv CLAIMS_SUMMARY_CL1302_r2.txt SUMMARY_CL1302_r2.md",E,6)
direct("I09",identify("A25").parents[1]/'handoff.py',row("A21",61).split()[1])
wfroot=identify('F48').parents[2]
direct('I10',wfroot/'features_v1.py','c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3')
direct('I11',wfroot/'bindings_20261211/prepare_wf31_features_241.sh','9fb75f09e086da3fe5bbcdb93bb30c12b18135bd29a0a20b225a24a8d62307b4')
direct('I12',identify('B19').parents[1]/'frozen/cl162v12/cl162/features_v1.py','7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af')
direct('I13',next(T.glob('cl990_*/GATE_CL990*.md')),'6ba417df52dc97cbfcbcb28e039fa274ffcb6fa6b513904770a676bb96856b51')
direct('I14',next(T.glob('cl1009_*/GATE_CL1009_7B*.md')),'1dfe8c15ce9841b88e0962a55af09ea3eff2ae42a05df2f9a7907285b1787a2d')
direct('I15',next(T.glob('cl1009_*/GATE_CL1009_R2*.md')),'1af496fd36626e8a4f5e06e96f26d790f9098c2f47bfb106cebf2edb3f4527c2')
for s,t,n in [('I16','I13','02'),('I17','I13','05'),('I18','I13','07'),('I19','I15','01'),('I20','I14','03'),('I21','I14','05'),('I22','I14','07')]:
    direct(s,*children(identify(t))[n])
def addfile(names):
    for s,v in names.items():direct(s,*v)
reading=links['I19'][0]
direct('I19',reading,'f21c2c8a0cba7a06b8de57dfd7c4e2027c9ad9c98bf40f7e1b8334f06f31c048')
direct('I23',reading.with_name('CLAIMS_'+reading.stem+'_4.txt'),'21495cf31bb365516e28e41b3d3470deeccd5f90b77e2665b198ae2dc0b86d85')
direct('I24',reading.with_name('DIFF_READING_7B_40474170_to_r3.txt'))
direct('I25',identify('I20').parents[2]/'SHA256SUMS_SUMMARIES_CL999H_02.txt','db138cb27b06739d725ff1b6add6b7fe280c13b5351bba9483ee80d75f6d27f5')
for i,n in enumerate((13,1,9,12),26):
    h,f=row('I25',n).split()
    direct('I'+str(i),identify('I25').parent/'summaries'/f[1:],h)
direct('I30',T/'cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md')
direct('I31',T/'cl156_policy_stage_registration/POLICY_STAGE_REGISTRATION_v1_0_FROZEN.md')
pack('I','work/INTERNAL_HANDOVER.txt work/RECHECK.tsv',32)
direct('I34',next(T.glob('cl1183*/DISPATCH*.md')),'697fc48ce8a478c0bc860790f77d0abc9b285650ad746f1ce9129200b01b0374')
direct('I35',next(T.glob('cl909*/WOMD*FROZEN.md')))
direct('I36',next(T.glob('cl945*/WOMD*FROZEN.md')))
pack('I','work/record.py work/final.py work/EVIDENCE.tsv',37)
pack('K','auto/SCOPE.tsv auto/KEYS.tsv auto/PHASES.tsv auto/runner.py auto/transport.py auto/fields.py auto/prepare.py auto/CHANGE.diff auto/ACCEPT.tsv auto/derive.py auto/CHECKS.tsv auto/REPORT_AUTO.md auto/CLAIMS_REPORT_AUTO.txt auto/policy.py auto/pair.py auto/observe.py auto/bounds.py auto/independent.py auto/FIELDS.tsv auto/trace.py')
pack('O','service/HANDOVER.tsv service/PROOF.tsv service/REPORT_SITE.md service/CLAIMS_REPORT_SITE.txt service/EXTERNAL.tsv service/DELTA.tsv')
pack('C','wf142/speed.py wf142/FEATURES.diff wf142/SPEED.tsv wf142/CHANGE.diff wf142/apply_session.py wf142/DEPENDENCIES.tsv wf142/derive.py wf142/REPORT_142.md wf142/CLAIMS_REPORT_142.txt wf142/STATIC.tsv')
pack('S','paper/points.py paper/BOTH.tsv paper/BANDS.tsv paper/DISTRIBUTION.tsv paper/limits.tsv paper/REPORT_TABLE.md paper/CLAIMS_REPORT_TABLE.txt paper/CHECKS.tsv paper/UNCERTAINTY.tsv paper/NOTES.tsv paper/DISPLACEMENT.tsv paper/DETAIL.tsv paper/CONCENTRATION.tsv paper/MEANS.tsv')
pack('J','womd/PLAN_B.tsv womd/SCOPE.tsv womd/NDP.tsv womd/K6.tsv womd/independent.py womd/REPORT_DENSE.md womd/CLAIMS_REPORT_DENSE.txt womd/REPORT_NDP.md womd/CLAIMS_REPORT_NDP.txt womd/PROOF.tsv womd/COST.tsv womd/derive.py',60)
pack('I','mtr/ACCEPT.tsv PENDING_CL1303.tsv TALLY.tsv work/qa.py',40)
pack("C","wf142/bridge.py wf142/phase.py wf142/MODULES.tsv",11)
direct("C14",wfroot/'contract.py','f3abcc321cd2749ce61c7ec45a743916cbd60dedbced1aed65f4b84093aaa5b2')
direct("C15",identify('B19').parents[1]/'frozen/cl259/cl259_core.py',sha(identify('G18')))
direct('S15',next(T.glob('cl900*/exec/REPORT_CL900.md')))
direct('S16',identify('S15').with_name('CLAIMS_REPORT_CL900.txt'))
for i,n in enumerate((20,21,8,24,7),17):
    h,f=row('I25',n).split()
    direct('S'+str(i),identify('I25').parent/'summaries'/f[1:],h)
bind('S06','paper/REPORT_TABLE_r2.md')
bind('S07','paper/CLAIMS_REPORT_TABLE_r2.txt')
pack('S','paper/REPORT_TABLE.md paper/CLAIMS_REPORT_TABLE.txt',22)
direct('O07',next(T.glob('cl817*/SUPPLEMENT_RELEASE_REV09_B3_SIGNAL_AND_P6_r5.md')))
direct('O08',T/'cl286_noise_controls_execution/amendment04_revision12_prelaunch/b3_signal.py')
pack('O','service/SHA256_CL1303_CUSTODY.txt service/RESPONSES.tsv',9)
bind('O03','service/REPORT_SITE_r2.md')
bind('O04','service/CLAIMS_REPORT_SITE_r2.txt')
pack('O','service/REPORT_SITE.md service/CLAIMS_REPORT_SITE.txt',11)
direct('J72',identify('J02').parent.parent/'cl1114_h/projection/projected.py')
pack('J','womd/adapter_r3.py womd/reader.diff womd/main_candidate_r3.py womd/emit.py womd/STATIC.tsv womd/ORACLE.tsv womd/DECISION.tsv womd/reader_plan.tsv',73)
register("J","analysis_core.py cl240_core.py cl243_core.py cl244_core.py cl253_core.py cl259_core.py cl298_core.py",identify('J03').parents[3]/'s12/records/cl885_candidate_and_A/candidate/dev35/cl298',81)
pack("J","womd/FORMULAS.tsv womd/PROVENANCE.tsv womd/preflight.py",88)
for i,v in enumerate(['cl298/cl245_core.py','womdr/draws.py','womdr/items18.py','cl298/cl247_core.py'],91):
 p=identify('J87').parents[1]/v
 direct('J'+str(i),p,data('W15')['code'][p.relative_to(T).as_posix()])
direct('I44',E/'ENV_CL1302.tsv')
pack('I','ENV_CL1303.tsv CANDIDATE_CL1303.tsv SOURCES_CL1303.tsv mtr/REFERENCE.tsv',45)
