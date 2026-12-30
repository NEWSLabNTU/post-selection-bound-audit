"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5520": [
  "cl_mainline_mtr_nuplan_heldout_20261225/DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "C5525": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "C5831": [
  "cl_mainline_coord_resume_20261226/takeover/bind131_29n.py",
  "f7fae0513abaf5342b520edb5ba27fda9cc3bd44641203ed412b59e9872f928c"
 ],
 "C5832": [
  "cl_mainline_coord_resume_20261226/takeover/records/bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "C5878": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "C5911": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/GAPS_08.tsv",
  "bc57734c0b307da8eb0d1202051689ff4144fb189361e653fd2f40e09c4a1d99"
 ],
 "C5927": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AND_DEV08_EXECUTORS_29N.md",
  "37b76810e337d5df0e8acb59da685b88e59204107d700826ddde41a6ab297ad6"
 ],
 "C5967": [
  "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
  "b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"
 ],
 "C5968": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7854": [
  "cl_mainline_coord_resume_20261226/takeover/P12_FIT_AND_DEV08_ISSUER_29N.md",
  "2752c656cf4b00577b9e44a2e8f5bfe84d83b6382d2c2fe2c1bc5f8ac4edc853"
 ],
 "C7855": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_FIT_AND_DEV08_ISSUER_29N.txt",
  "4ca85cc50a57406325c9cb1fcb8cefae00995209e5592079f34b4b432d795221"
 ],
 "C7856": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/step0_issuer.py",
  "d631e688223333827b73419cb60c69cb2f3cf1263e199aa3068e0122a275c900"
 ],
 "C7857": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/step0_issuer.txt",
  "7c5a19b30af0b7f2d93897bd35b3f6f2bca4e3651e1a1ab6a0acab601763a0a8"
 ],
 "C7801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AND_DEV08_EXECUTORS_29N.txt",
  "f5695530a2483f527409e063b31ec0ad05aa624f5f742535ee7412f1f0b5adf0"
 ],
 "C7805": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/joint_n/records/basis_joint.txt",
  "c56ace74947bc7acf4e1a59276fe4a3d20b7a613aa4eb63b32e5be06f1f380c8"
 ],
 "C7819": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C7820": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/packing_gate.py",
  "9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"
 ],
 "C7821": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/order_gate.py",
  "1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"
 ],
 "C7824": [
  "cl1332_mtr_nuplan_118/dev08_29m/ORDER_08.in.json",
  "0ef91878945e1eb6cbcd351dfdaf17a9f8b86f9a43f257d258f29e9483448c0c"
 ],
 "C7825": [
  "cl1332_mtr_nuplan_118/dev08_29m/PACKING_08.in.json",
  "6c2112db4a62528cf5f65f5e0a16e3f6a1584da7a35bbc93e9b774a64c7041db"
 ],
 "C7829": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/adapter08.py",
  "bea468c64d979d9369a8507b3c1b8805517c7a4fdaea7b4ad38729394ad77db9"
 ],
 "C7834": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_T01_P01_B01.md",
  "0d472cadb16c6b195a08279cee89c69f36c10639fac89d081a0edef4596ca1c7"
 ],
 "C7835": [
  "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/REPORT_B01_SCOPE_02.md",
  "936b5a0db9244843970ca23f538025a00708f5cddefe53200373fa370faaf08e"
 ],
 "C7836": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/REPORT_DEV08_PREP.md",
  "b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"
 ],
 "C7837": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "C7841": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/CLAIMS_REPORT_DEV08_T01_P01_B01.txt",
  "69e071492be7fd4d20d947fa40308e88e98ef84ea58d4c9a5b381ceb935a3b3d"
 ],
 "C7842": [
  "cl1332_mtr_nuplan_118/pc_b01_scope_1228/scope02/CLAIMS_REPORT_B01_SCOPE_02.txt",
  "c234e11355160449af81f20caaca0cfe9390956ee4995eac9a42667fdee65ea3"
 ],
 "C7843": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/CLAIMS_REPORT_DEV08_PREP.txt",
  "c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"
 ],
 "C2457": [
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
  "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
 ],
 "C2458": [
  "cl1332_mtr_nuplan_118/exec/score_gates/make_receipts_mtr.py",
  "b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"
 ],
 "C2620": [
  "cl_mainline_coord_resume_20261226/takeover/parallel08_pc01/b01_defer_receipt.py",
  "61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"
 ],
 "C2449": [
  "cl1332_mtr_nuplan_118/exec/score_gates/packing_parallel.py",
  "88332c005719cd3e54798a69672ac685aa896d0e9d2fa445644b29e56d21dc86"
 ],
 "C2754": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/gate08.py",
  "100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"
 ],
 "C7810": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/HANDOFF_ADAPTER_29M.md",
  "18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"
 ],
 "C7811": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/CLAIMS_HANDOFF_ADAPTER_29M.txt",
  "066e0d0894f2f936c7b79b688ed4ec8410d9fb7c4a3d3cc9ed90d20f0c201499"
 ],
 "C7875": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/index_c125_n.py",
  "bf3cc232ad690affa4afcfdfb75050603c4771916a3e75d62e65962249e1eb82"
 ],
 "C7876": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/index_c125_n.txt",
  "b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/source_issuer_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast,difflib
    me()
    doc=pair('C7854','C7855')
    for a,c in [('C5927','C7801'),('C7834','C7841'),('C7835','C7842'),('C7836','C7843'),('C7810','C7811')]:pair(a,c)
    refs={l.split(' | ')[0]:l.split(' | ')[1:] for l in doc if re.match(r'C\d+ \| sha \|',l)}
    for k in pins:
        raw(k)
        if k in refs:eq(k+' r3',refs[k],['sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
    eq('same sources', (pins['C5967'],pins['C5968']),(pins['C2458'],pins['C7819']))
    eq('issuer only','仅用原行政结构和本机代码' in doc[5] and '不伪造通过' in doc[5],True)
    eq('B01 halt','未到 RANK_BOUND' in lines('C7834')[47],True)
    eq('historical dispatch',"b10['status'] == 'pass'" in lines('C7836')[175],True)
    for k,ns in {'C2458':[37,38,39,40,41,42,43,44,45],'C2457':[276,278,284],'C2620':[240,241,242,249,292],'C7819':[49,53,56,58,71,73],'C7821':[17,28,33],'C7820':[33,38]}.items():
        z=lines(k)
        for n in ns:log(k,n,z[n-1])
    source=raw('C2458').decode('ascii').splitlines(keepends=True)
    # Unapplied review excerpt. No directory creation, signing or output call.
    existing=source[34:45]
    proposed=existing.copy()
    proposed[4]=proposed[4].replace("b10['status'] == 'pass'", "m['seed'] == 20261008 and b10['status'] == 'over_line'").replace('B10 is not a full pass','not the recorded 08 order exception')
    proposed[7:]=[
        "verify_original_parents_and_evidence_before_projection()\n",
        "rank_projection = "+existing[8].split("json', ",1)[1].rstrip()[:-1]+"\n",
        "order_projection = "+existing[9].split("json', ",1)[1].replace("status='pass'","status=b10['status']"),
        existing[10].rstrip()[:-1]+"\n"]
    eq('proposal has no writer',not any(x in ''.join(proposed) for x in ['json_new','mkdir','OUT /']),True)
    eq('projection definitions',len([x for x in ast.parse(''.join(proposed)).body if isinstance(x,ast.Assign) and x.targets[0].id in ('order_projection','rank_projection')]),2)
    with (W/'records/issuer_fragment.diff').open('x',encoding='utf8',newline='\n') as f:
        f.writelines(difflib.unified_diff(existing,proposed,'make_receipts_mtr.py:35-45 (review excerpt)','unapplied 08 projection only (no CLI or sink)',n=5))
    log('Unapplied fragment only. Required guard in separate candidate, no callable sender or writer. Existing command and statuses unchanged.')
    me()
    log('RESULT: PASS')
