"""28F. Administrative source pins and command inventory only. No imports from the research project."""
import hashlib
import json
import re
from pathlib import Path

T = Path('D:/Codex/2026-10-23/task-5')
BASE = Path(__file__).resolve().parent
REFS = [
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.md",
  "96374c84fba47090258b1e29d45b64849573f96285b7fafc4f87f5fe05962f98"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_WF_WOMD_TABLE2_SCOPE_28F.txt",
  "c269ef9e8d747a672c18ec772c19c487f1270357e0c37dda613e76fc207453fc"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_28f.json",
  "947183d2919a669331708eecce794cccff6ec1ef452a0b7126c624422a431f5b"
 ],
 [
  "cl1328_wf_origin/range_a04_28d/HANDOFF_A04_WF_WOMD_28D.md",
  "936bec2dae11808920258032e6c9b79752d3ead1351031a1225450bee7c1490d"
 ],
 [
  "cl1328_wf_origin/range_a04_28d/CLAIMS_HANDOFF_A04_WF_WOMD_28D.txt",
  "387fa5d29980d7c243b32b05b37b7c272197abc863d64752bb66f1b8a47570cd"
 ],
 [
  "cl1329_keyan11/b2_1226/b2_item4b_01.py",
  "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/PRECISION_STOP_AND_CUSTODY_R2_20261228.md",
  "7a46382eeeef19685de71265de10e89dd8cad5217920b3d9be3339edf5d8a55c"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRECISION_STOP_AND_CUSTODY_R2_20261228.txt",
  "db5e83499d13188b2c191ecd44f8f173b0d85ebcfa85ff8f34a7b0f177a50777"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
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
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/action_ledger.py",
  "d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001"
 ],
 [
  "cl436_womd_reader_implementation/k31_cl1027/wf/WF.md",
  "76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"
 ],
 [
  "cl1328_wf_origin/evidence_link_pc_1228/once28/HANDOFF_WF241_IDENTITY_AM28_r2.md",
  "c10d19e711a6991cc620424ad839c605bf6c5f36f2f4e8b26258a418286c19f8"
 ]
]
SCOPE = ['0–4','0','0–3','1–2','0','1–3','3','0,3','0,4','2','2','1–2','1–2','1','1–2','1,3']
TRACE = [
 [
  "records/init28f.txt",
  "ffa0f89cc626d61724cbbca89e1af97ba953bc5963df263cdb9dcd8d5fe603e5"
 ],
 [
  "records/calls28f.jsonl",
  "c52ecce8221edc7eda7da22ce700631d9e1a52d2d8a88b79352d2b849a984ae6"
 ],
 [
  "records/finish_inputs28f.jsonl",
  "c372f8b2006dc4ec26fb1c76fb79be5a4d9814a147e6af32f9cb957cb324ad30"
 ]
]

def sha(data):
    return hashlib.sha256(data).hexdigest()

def scan():
    def check(context, want, got):
        ok = type(want) == type(got) and want == got
        print(context, 'expected', repr(want), 'observed', repr(got), 'MATCH' if ok else 'HOLD',
              file=out, flush=True)
        if not ok:
            raise SystemExit(2)

    print('28F PC. Premise file inventory. sha256. No recursive queries.', file=out)
    docs = {}
    for i, (name, expected) in enumerate(REFS, 1):
        raw = (T / name).read_bytes()
        check('前提 §' + SCOPE[i-1] + ' C' + str(i) + ' ' + name, expected, sha(raw))
        if i in (1, 2, 5, 8):
            docs[i] = raw.decode('utf-8-sig').splitlines()
    for i in (1, 4, 7):
        rr = docs[i+1]
        check('C%d fill' % (i+1), 'draft sha256 after fill: ' + REFS[i-1][1], rr[1])
        check('C%d result' % (i+1), 'RESULT: PASS', rr[-1])
    entries = [s.split(' | ') for s in docs[1] if re.match(r'^C[0-9]+ \| ', s)]
    check('dispatch entries', 9, len(entries))
    for k, kind, label, h in entries:
        # Verify only against original receipt text. Never dereference receipt targets here.
        path = T / label[3:]
        line = f'{k} {kind} {path} expected {h} | observed {h} | MATCH'
        check('28F receipt match count ' + k, 1, docs[2].count(line))
    for name, h in TRACE:
        check('工具 §4 ' + name, h, sha((BASE / name).read_bytes()))
    first, *old = [json.loads(s) for s in (BASE / TRACE[1][0]).read_text(encoding='utf-8').splitlines()]
    other = [json.loads(s) for s in (BASE / TRACE[2][0]).read_text(encoding='utf-8').splitlines()]
    rows = old + other
    check('preparation calls', list(range(1, 9)) + [11,12,13], [c['n'] for c in rows])
    bad = re.compile(r'(?i)(?:^|[;|&{\s])((?:remove|clear|set|move|copy|rename|stop|start|add|new|out|invoke)-(?:item|process|content|file|acl|expression|webrequest)|rmdir|rm|mv|del|rd|erase|unlink|sudo|ssh|scp|rsync|icacls|chmod|taskkill|git|curl|python|pwsh|bash|cmd|kill|tee|truncate|robocopy)(?=[\s;(]|$)|\.(?:delete|write|move)\(|(?<!-)>')
    print('Source: Codex in-turn captured 28F PowerShell payloads, including the common function prefix. Operations, not quoted file contents. No claim of coverage outside the listed commands.', file=out)
    for c in rows:
        label = str(c['n']) + ' ' + c['note']
        check(label + ' rc', 0, c['rc'])
        check(label + ' operations', [], bad.findall(first['prefix'] + c['cmd']))
    print('工具 9,10,14 = exclusive local transcript writes. Later editorial writes, audit invocation, commit gate and delivery binding are manually accounted in handoff section 4.', file=out)
    print('RESULT: PASS', file=out)

if __name__ == '__main__':
    with (BASE / 'records/administrative28f.txt').open('x', encoding='utf-8', newline='\n') as out:
        scan()
