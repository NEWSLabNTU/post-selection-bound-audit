"""Final fact table of CL1118 section A: FACTS_CL1118_01.tsv plus the readback records, the index copies on the PC, the rule behind the
exclusions, the name search on the PC and the free-space readings; everything is read from files here.
Usage: python -B make_facts.py <out tsv (new)> <out txt (new)>"""
import hashlib, json, os, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent.parent; CP = H.parent; T5 = CP.parent
PREP = T5 / 'cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep'; IX = PREP / 'post_checkpoint_executor/work/indexes'
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest(); rel = lambda p: 'T5/' + str(Path(p).relative_to(T5)).replace('\\', '/')
rows = [x.split('\t') for x in (H / 'FACTS_CL1118_01.tsv').read_text(encoding='utf-8').splitlines()]; log = []
def add(item, seed, what, path): rows.append([item, seed, what, rel(path), 'sha256 ' + sha(path)])
R = CP / 'n0_entry/records'
for s, raw, chk in (('20261006', R / 'cl1092_readback06_final_01.txt', CP / 'readback_cl1092/outputs/CHECK_FINAL_01.txt'), ('20261007', R / 'cl1092_readback07_final_01.txt', CP / 'readback_cl1092/outputs/CHECK_FINAL_01.txt'),
                    ('20261008', R / 'readback08_final_01.txt', CP / 'dense08_ledger/server_tmux_20261213/CHECK_READBACK_FINAL_02.txt')):
    add('D-1', s, 'readback after the ledger ended: raw output', raw); add('D-1', s, 'readback: item by item check', chk)
add('D-1', '06 and 07', 'readback accepted by the coordinator', T5 / 'cl1093_gate_cl1092_return_and_sources_digest_133/GATE_CL1093_CL1092_RETURN_AND_SOURCES_DIGEST_133.md')
add('D-1', '06, 07 and 08', 'coordinator list of what to bind', T5 / 'cl1094_gate_cl1093_sources_digest_return/GATE_CL1094_CL1093_SOURCES_DIGEST_RETURN.md')
add('D-1', '20261008', 'final delivery of the 08 ledger', CP / 'DELIVERY_DENSE08_LEDGER_FINAL_20261213.md')
for s in ('20261006', '20261007', '20261008'): add('D-1', s, 'receipt copy on the PC', H / f'receipts/receipt_{s}.json')
for n in ('launch_08.json', 'supervise_08.sh', 'run_ledger_08_root.sh'): add('D-2', '20261008', 'copy on the PC', H / 'receipts' / n)
add('D-2', 'all', 'window table copy on the PC', PREP / 'post_checkpoint_executor/work/final_evidence_r4/native/windows.jsonl')
for n in ('stage0/windows.jsonl', 'cache/WINDOWS.jsonl', 'EXCLUDED_INPUT_WINDOWS.jsonl'): add('D-4', 'all', 'list copy on the PC', IX / n)
PUSH = CP / 'contract_r3/cl1060_clone_transport_probe'
add('D-4', 'all', 'rule behind the exclusions (A5)', PUSH / 'push23_2026-11-17/cl250_womd_eval_ledger_forward/PROMPT_CL250_womd_eval_ledger_forward.md')
add('D-4', 'all', 'rule behind the exclusions (registration line 50)', PUSH / 'push14_2026-11-15/womd_registration/WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md')
# names only: is there a K31 feature table in this line's two PC folders
hits = []; count = 0
for top in (CP, PREP):
    for d, _, files in os.walk(top):
        for f in files:
            count += 1
            if 'feature' in f.lower(): hits.append(rel(Path(d) / f))
log.append(f'PC_NAMES files {count} with feature in the name {len(hits)} distinct names {sorted({h.split("/")[-1] for h in hits})}')
rows.append(['D-3', 'all', 'files with "feature" in the name in this line\'s two PC folders', str(len(hits)), 'distinct names: ' + ', '.join(sorted({h.split('/')[-1] for h in hits}))])
# free space readings of 133 on 12-13
read = []
for f in ('dense08_final_133_01.txt', 'cl1091_receipts133_01.txt', 'afterdrop_host133_01.txt', 'cl1118_inputs_01.txt', 'cl1118_space133_01.txt'):
    t = (R / f).read_text(encoding='utf-8', errors='replace').replace('/dev/nvme0n1p2 122068992 ', 'INODES '); now = None
    for x in t.splitlines():
        m = re.match(r'NOW (\S+)', x); now = m[1] if m else now
        m = re.match(r'/dev/\S+ +\d+ +\d+ +(\d+) +\d+% (/|/mnt/p5plus)$', x)
        if m: read.append((now, m[2], m[1], f)); continue
        m = re.match(r'(/|/mnt/p5plus) +\d+ +\d+ +(\d+)$', x)
        if m: read.append((now, m[1], m[2], f)); continue
        m = re.match(r'(/|/mnt/p5plus) +(\d+)G +\d+%$', x)
        if m: read.append((now, m[1], m[2] + ' GiB (rounded)', f))
for x in dict.fromkeys(read): rows.append(['D-5', 'all', f'free on {x[1]} at {x[0]}', x[2], x[3]]); log.append('SPACE ' + ' | '.join(x))
ext = [int(v) for v in re.findall(r'with 4-byte ordinal (\d+) (\d+)', (T5 / 'cl436_womd_reader_implementation/k31_cl1027/cl1084_g/records/BASIS_RAW.txt').read_text(encoding='utf-8'))[0]]
free = {v: int([x for x in read if x[1] == v][-1][2]) for v in ('/', '/mnt/p5plus')}
log += [f'EXTRACT per seed {ext[0]} three {ext[1]}', f'LEFT /mnt/p5plus after three extracts {free["/mnt/p5plus"] - ext[1]}', f'LEFT / after one extract {free["/"] - ext[0]}',
        f'MINUTES at 17.3 MB/s one extract {ext[0] / 17.3e6 / 60:.1f} three {ext[1] / 17.3e6 / 60:.1f} one whole ledger {28961202176 / 17.3e6 / 60:.1f}', f'FACT_ROWS {len(rows) - 1}']
with open(sys.argv[1], 'x', encoding='utf-8', newline='\n') as f: f.write('\n'.join('\t'.join(map(str, r)) for r in rows) + '\n')
Path(sys.argv[2]).open('xb').write(('\n'.join(log) + '\n').encode()); print('\n'.join(log)); print(sha(sys.argv[1]))
