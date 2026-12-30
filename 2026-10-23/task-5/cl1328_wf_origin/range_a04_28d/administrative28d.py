"""Only record the fixed public sources for the WF part and audit our PC commands.
This script neither imports a study program nor follows any references."""
import re, json
from pathlib import Path
from hashlib import sha256

FILES = [
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.md",
  "d0795d032a6209bad063ea8baeed10f31bb9b062847ebd293fe7c1fe4e18255c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_A04_HISTORY_AND_CONDITIONAL_DIAGNOSTICS_28D.txt",
  "5fcdad5589ce6377e2714f05bbdca17de026345fb4077303bcf8d1d624e91ff3"
 ],
 [
  "cl_mainline_range_table_20261224/NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.md",
  "1ba0d3576973573575ca2867fae170ca9f993340ee853397d1b592ab587b00fc"
 ],
 [
  "cl_mainline_range_table_20261224/CLAIMS_NOTE_TO_COORDINATOR_LABEL_FREE_RANGE_TABLE_20261224.txt",
  "dc63a752b72a89f0ca8b952ba2ab0a2ce7d8ddd7f3c1b76fe5dc7c01720eef67"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_A04_diagnostic_28d.json",
  "d97dc02f01f1483523ef3f017c8268e33d032e14e1ae60f9409692219587045d"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/ORDER_AUX_FOUR_PC_EVIDENCE_20261228.md",
  "1faa591273408be8edea34f5d06c1b822bf857abbd240630c1446e178c047bba"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_ENGINEERING_WOMD_28A.md",
  "c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4"
 ],
 [
  "cl1328_wf_origin/aux_aw2_pc28/HANDOFF_AW2_W05_PC28.md",
  "cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p5x/build_candidates_wf.py",
  "d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p5_phase_b_cl1014/code/build_eval_wf_b.py",
  "794f404bfda400530e23646a07c64dab2604d28b1f19a20272959e960de5b452"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p5_phase_a_cl1014/scripts/p5code_r2/unitraj_copy/unitraj/datasets/base_dataset.py",
  "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p5_phase_a_cl1014/scripts/p5code_r2/unitraj_copy/unitraj/datasets/wayformer_dataset.py",
  "d2bb739f1d9f9a3cb99b9590639816bc785ce0f294eb5e41ab52c192a7a34490"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p5x/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/action_ledger.py",
  "d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/DELIVERY_CL1020_30_BATCH2A_P5X_SEG2_20261212.md",
  "33029e5d71413d1b6af3274c19522f395180f5ca8838d77c8e580353e920e9be"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p5_phase_b_cl1014/DELIVERY_P5B_CL1014_05_20261211.md",
  "23a506a711e277f40c8bb3cc6bbacd5cf9c260b85edfed36230d18896fcab9db"
 ],
 [
  "cl436_womd_reader_implementation/k31_cl1027/wf/WF.md",
  "76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"
 ],
 [
  "cl1328_wf_origin/evidence_link_pc_1228/once28/HANDOFF_WF241_IDENTITY_AM28_r2.md",
  "c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/ref_xy30.py",
  "e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/noise_wf.py",
  "65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01"
 ],
 [
  "cl1328_wf_origin/aux_aw2_pc28/CLAIMS_HANDOFF_AW2_W05_PC28.txt",
  "30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt",
  "53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_AUX_FOUR_PC_EVIDENCE_20261228.txt",
  "511d4a1248c53c7bccba2e2f62b7d679d864163fa5be6b87f6c902bb6eb60f5c"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 [
  "cl1304_keyan10_execution/wayformer/RECEIPT_WOMD_CL1304.md",
  "3e29ab2039fed9aacca9c1d9db233be1e13d66c6cb34d9f6d381852a3fe7ab2d"
 ]
]
T = Path('D:/Codex/2026-10-23/task-5')
D = Path(__file__).resolve().parent
R = D/'records'


def check(k, expected, observed):
    print(k, 'expected',expected,'observed',observed,file=f,flush=True)
    if type(expected)!=type(observed) or expected!=observed:
        raise ValueError(k)


with (R/'administrative28d.txt').open('x',encoding='utf-8') as f:
    check('administrative directory only', True, D==T/'cl1328_wf_origin/range_a04_28d')
    check('input scope',28,len(FILES))
    texts={}
    for i,(name,expected) in enumerate(FILES,1):
        b=(T/name).read_bytes()
        check('C'+str(i)+' source or administrative text',expected,sha256(b).hexdigest())
        if i in [2,4,10,24,25,26]:
            texts[i]=b.decode('utf-8-sig').splitlines()
    for i,j in [(1,2),(3,4),(6,26),(7,25),(8,24)]:
        check('C%d adjacent draft' % i, 'draft sha256 after fill: '+FILES[i-1][1],texts[j][1])
        check('C%d adjacent tail' % i,'RESULT: PASS',texts[j][-1])
    check('P5B L43 fixed base projection matches the named source',True,FILES[10][1] in texts[10][42])
    check('P5B L46 fixed subclass matches the named source',True,FILES[11][1] in texts[10][45])
    check('P5X and P7 history source bytes',FILES[12][1],FILES[13][1])
    raw=(R/'actions28d.jsonl').read_bytes()
    check('Codex capture', '0f6e2abb78463be9076eb6428a5f221b7137ba84765311b1d021fdf3cc4c39fd',sha256(raw).hexdigest())
    ctx,*actions=map(json.loads,raw.decode('utf8').splitlines())
    check('command range',list(range(1,17)),[a['id'] for a in actions])
    check('PC exits',[0]*16,[a['rc'] for a in actions])
    # Shell verb scan. File names, pattern literals and input text are not executed.
    pat=re.compile(r'(?i)(?:^|[;|&{\s])((?:remove|clear|set|move|copy|rename|stop|start|add|new|out|invoke)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|python|pwsh|bash|cmd)(?=[\s;(]|$)|\.(?:delete|write|move)\(')
    for a in actions:
        label='D%d '%a['id']+a['reason']
        body=a['cmd']
        check(label,[],pat.findall(ctx['prefix']+body))
        print('nonrecursive selectors',a['id'],[v for v in body.split(';') if 'Get-ChildItem' in v],file=f)
    print('Only source/receipt attribution and PC command scope. No research-content tests or workload.',file=f)
    print('PASS',file=f)
