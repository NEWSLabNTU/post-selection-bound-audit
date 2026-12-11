"""Fill PACKET_CL802 from source files (no hand-copied values)."""
import json, sys
from pathlib import Path
T5 = Path(sys.argv[1]); tpl = Path(sys.argv[2]); out = Path(sys.argv[3])
s = tpl.read_text(encoding='utf-8')
U = T5/'cl649_three_model_tech_survey/repos/UniTraj/unitraj'
wl = (U/'models/wayformer/wayformer.py').read_text(encoding='utf-8').replace('\r','').splitlines()
bl = (U/'datasets/base_dataset.py').read_text(encoding='utf-8').replace('\r','').splitlines()
code_w = "```python\n# wayformer.py lines 64-67\n" + "\n".join(wl[63:67]) + "\n# wayformer.py lines 130-131\n" + "\n".join(wl[129:131]) + "\n```"
code_b = "```python\n# base_dataset.py lines 618-622\n" + "\n".join(bl[617:622]) + "\n```"
plan = (T5/'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md').read_text(encoding='utf-8').splitlines()
mc = json.loads((T5/'cl788_wayformer_ledger_stage_b/records/rehearsal_r4_exec_01/readback_174/model_check.json').read_text(encoding='utf-8'))
summ = {}
for line in (T5/'cl788_wayformer_ledger_stage_b/records/REHEARSAL_174_SUMMARY_RAW.txt').read_text(encoding='utf-8').splitlines():
    if line.startswith('WINDOW '):
        w = json.loads(line[7:]); summ[len(summ)] = w
rows = ["| window | occupied slots | L | actions | order | max xy diff (m) | Top-1 identical | passes ≤1e-3 m |", "|---|---|---|---|---|---|---|---|"]
names = ['reversal', 'drawn #1', 'drawn #2', 'drawn #3']
for i, r in enumerate(mc['results']):
    w = summ[i]
    for j, p in enumerate(r['permutations']):
        rows.append(f"| {i+1} | {w['occupancy']} | {w['L']} | {w['actions']} | {names[j]} | {p['max_xy_m']:.4f} | {p['top1_same']} | {p['passed']} |")
    rows.append(f"| {i+1} | | | | same-input repeat | {r['repeat']['max_xy_m']:.4f} | {r['repeat']['same_top1']} | |")
i2 = json.loads((T5/'cl788_wayformer_ledger_stage_b/records/rehearsal_r5_exec_01/i2.json').read_text(encoding='utf-8'))
ir = i2['rows']
i2_line = (f"{sum(x['passed'] for x in ir)} of {len(ir)} runs pass; maximum coordinate difference {max(x['max_xy_m'] for x in ir):.3e} m; "
           f"Top-1 identical in {sum(x['top1_same'] for x in ir)} of {len(ir)}.")
i3 = json.loads((T5/'cl788_wayformer_ledger_stage_b/records/I3_R5_RAW.txt').read_text(encoding='utf-8').split(' ',1)[1])
t3 = ["| window | native inputs | candidates | deletions | replacements | violations |", "|---|---|---|---|---|---|"]
for k, r in enumerate(i3['rows']):
    c = r['checked']; v = sum(r['slot_pair_or_candidate_violations'].values())
    t3.append(f"| {k+1} | {c['S0']} | {c['candidate']} | {c['D']} | {c['R']} | {v} |")
def sent(line, tag):
    parts = [p for p in line.split('。') if p.strip()]
    return '\n'.join('  > ' + p.strip() + ' [' + tag + ']。' for p in parts)
rep = {'{{CODE_WAYFORMER}}': code_w, '{{CODE_BASE}}': code_b, '{{PLAN71|C08}}': sent(plan[70], 'C08'), '{{PLAN72|C09}}': sent(plan[71], 'C09'),
       '{{PLAN318|C10}}': sent(plan[317], 'C10'), '{{TABLE_PERM}}': "\n".join(rows), '{{I2_LINE}}': i2_line, '{{TABLE_I3}}': "\n".join(t3)}
for k, v in rep.items():
    assert s.count(k) == 1, k
    s = s.replace(k, v)
out.write_text(s, encoding='utf-8', newline='\n')
print('written', out)
