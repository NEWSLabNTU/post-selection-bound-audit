"""28D NM. Pure text only, no project imports; package references are never followed."""
from pathlib import Path
import ast, hashlib, sys
w = Path(__file__).resolve().parent
t = w.parents[1]
def digest(data):
    return hashlib.sha256(data).hexdigest()
sources = {
 "0": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/build_dev_inputs.py",
  "5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599"
 ],
 "1": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/check_all.py",
  "4591beac75a586009c691f1d4b783a63479a6c1f93d5947dd87d4b98c7e6a16d"
 ],
 "2": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/make_package.py",
  "1af373d0ff2fb8b9d3b6bab9677f48980f4efd513c4658044486016a40950754"
 ],
 "8": [
  "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/ledger_4090_r2.py",
  "6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e"
 ],
 "11": [
  "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
  "15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"
 ],
 "20": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work/entry.py",
  "3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe"
 ],
 "21": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/work/editor.py",
  "048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259"
 ],
 "22": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/run_raw_window.py",
  "b08156c4c581188885fb8f5a3af037471e0b96eec3d69ac01fe785353878f96b"
 ],
 "25": [
  "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "26": [
  "cl829_mtr_formal_training_entry/exec/mtr_scoring_20261212/bundle_s06_r2/candidate_01/index_mtr_ledger.py",
  "f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e"
 ],
 "32": [
  "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/package_r1/label_free_entry/real_window/mtr_source_readback/bound_source/unitraj/datasets/base_dataset.py",
  "c190bd89a2dfbe9f278f4bfbd3b906810d5f37ff4bb8c66ba7ff2fa9de9701d3"
 ],
 "37": [
  "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/r1/runtime/policy31/features_v1.py",
  "c3ddc603dcdf54f1e73695b4a4056bbdbffebcec1ffee9166ffe9fe5a7aba9e3"
 ]
}
tools = [["cl958_reviewer_tools_v6/r3/commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],["cl958_reviewer_tools_v6/r3/review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"],["cl958_reviewer_tools_v6/r3/gate_all.py","9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"]]
with (w/'records'/'source_contract28d.txt').open('x', encoding='utf-8') as f:
    def write(*msg):
        print(*msg, file=f, flush=True)
    def pin(k, value, expected):
        write(k, 'observed', value, 'expected', expected)
        if value != expected:
            raise SystemExit('binding differs: '+k)
    pin('self-before', digest(Path(__file__).read_bytes()), sys.argv[1])
    rows = {}
    for i, (p,h) in sources.items():
        blob=(t/p).read_bytes()
        pin('method '+i+' '+p,digest(blob),h)
        rows[int(i)]=blob.decode('utf-8-sig').splitlines()
    for p,h in tools:
        pin('tool '+p, digest((t/p).read_bytes()), h)
    known=ast.literal_eval(next(n.value for n in ast.parse('\n'.join(rows[2])).body if isinstance(n,ast.Assign) and any(isinstance(a,ast.Name) and a.id=='KNOWN' for a in n.targets)))
    for j in (20,21,22):
        member,h=sources[str(j)]
        rel=member.split('/package_r1/')[1]
        pin('make_package 19-21 '+rel,h,known[rel])
    pin('check_all 23-24 A8 program',sources['0'][1],rows[1][23].split("'")[1])
    write('Scope: referenced lines in PC method files, not a deployed or accepted dataset.')
    for j, rr in [(0,[94,96,147,156,192,196,197,203,217,235]),(1,[16,18,19,21,22]),(8,[79,82,84,247,393,399]),(11,[29,60,63,66,68,92,151]),(20,[26,27,38,41,56,58,89]),(21,[17,37,39,61,72,75]),(22,[164,165]),(25,[15,220,238]),(26,[43,45,48,50,53,56]),(32,[548,564,565,569,577,581,601,623,624,698]),(37,[31,33,44,118,125,278,322,345,346,399,400])]:
        for line in rr:
            write('%s:%s'%(j,line), rows[j][line-1].strip())
    pin('self-after',digest(Path(__file__).read_bytes()),sys.argv[1])
    write('Static bindings: 12 method files, 3 reviewer tools, 4 internal method pins. No actual input, run or acceptance tested.')
print('PC static bindings recorded')
