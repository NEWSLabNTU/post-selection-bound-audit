"""CL135 step 2: 7b-T throughput window list by the V1.2 4.3 rule, using the 7a tool's own throughput_sample
(seven_a_tools.py b895a371...).  Input: LW_WINDOWS.csv (b2b21a64...) only.  city is not in the input and is left
empty (output column only; the rule does not use it)."""
import csv
import hashlib
import importlib.util
import json
import sys

LW = r'D:\Codex\2026-10-23\task-5\cl131_post_seed2_tools\phase_b\results\b8_241\out\LW_WINDOWS.csv'
LW_SHA = 'b2b21a6411dafff6c20c140368ce191f820f5d3a2df925def290212d39e92754'
TOOL = r'D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21\code\seven_a_tools.py'
TOOL_SHA = 'b895a37136231f4ad37d57b1e810c4b6e902b51b6964ef87e49c6ca9fa382d40'
K = 14


def sha(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def main(out_csv, out_txt):
    assert sha(LW) == LW_SHA, 'LW_WINDOWS.csv SHA'
    assert sha(TOOL) == TOOL_SHA, 'seven_a_tools.py SHA'
    spec = importlib.util.spec_from_file_location('seven_a_tools', TOOL)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    rows = []
    with open(LW, encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f):
            L = int(r['L_w'])
            rows.append({'model': 'autobot', 'split': 'development_v2_full', 'window_id': r['window_id'],
                         'vehicle_day': r['vehicle_day'], 'recording_id': r['recording_id'], 'city': '',
                         'N': int(r['N_w']), 'K': K, 'L': L, 'A': K * L, 'legal_swap': L >= 1})
    sel = mod.throughput_sample(rows)
    keys = ['stratum', 'rank_within_stratum', 'window_id', 'vehicle_day', 'recording_id', 'N', 'K', 'L', 'A', 'selection_sha256']
    with open(out_csv, 'w', encoding='utf-8', newline='\n') as f:
        w = csv.DictWriter(f, fieldnames=keys, lineterminator='\n')
        w.writeheader()
        for s in sel:
            w.writerow({k: s[k] for k in keys})
    with open(out_txt, 'w', encoding='utf-8', newline='\n') as f:
        f.write(''.join(s['window_id'] + '\n' for s in sel))
    legal = sorted((r for r in rows if r['legal_swap']), key=lambda r: (r['L'], r['window_id'].encode('utf-8')))
    print(json.dumps({'legal_windows': len(legal), 'selected': len(sel),
                      'per_stratum': [sum(1 for s in sel if s['stratum'] == k) for k in range(4)],
                      'stratum_L_ranges': [[min(s['L'] for s in sel if s['stratum'] == k), max(s['L'] for s in sel if s['stratum'] == k)] for k in range(4)],
                      'list_csv_sha256': sha(out_csv), 'list_txt_sha256': sha(out_txt)}))


if __name__ == '__main__':
    main(*sys.argv[1:3])
