"""Frozen-core touch ledger for REPORT_CL436: file-level SHA (unchanged, bundled as-is) and function-level SHA of each
frozen function next to its WOMD re-expression in womdr/*.py. SHA over the exact source segment (UTF-8, as in file).

usage: python touch_ledger.py <task5_root> <code_root> <out.json>
"""
import ast
import hashlib
import json
import os
import sys


def seg(path, name):
    src = open(path, encoding='utf-8').read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and node.name == name:
            s = ast.get_source_segment(src, node)
            return hashlib.sha256(s.encode('utf-8')).hexdigest(), node.lineno, node.end_lineno
    return None, None, None


def fsha(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def main(t5, code, out):
    T = [  # (frozen file, frozen function, womdr file, womdr function, change, spec reference)
        ('cl197_womd_probe_stage1/statistics_core.py', 'label_values', 'womdr/items18.py', 'label_values_formal',
         "absolute (matched) probability on both sides oriented as abs(selected) > abs(unselected) (side 'in')",
         'spec line 77; B:74-76'),
        ('cl197_womd_probe_stage1/statistics_core.py', 'bootstrap', 'womdr/items18.py', 'cl197_bootstrap',
         'indices = shared M[0:2000] from PCG64(20261115) instead of an internal PCG64(20261114) generator',
         'spec line 71; A:400; B:78'),
        ('cl197_womd_probe_stage1/score_and_analyze.py', 'analyze', 'womdr/items18.py', 'window_row_items18',
         'formal inputs, compact ordinal k as stream index, no E_over_nuPlan (Disposition 3)',
         'spec lines 50, 75; Disposition 3'),
        ('cl253_swap_information_final_and_cg_f1/code/cl253_core.py', 'donor_draw', 'womdr/item12.py', 'Item12Hook',
         'donor generator PCG64(SeedSequence([20261118,12,seed_index,u])), u lexical; same integers call',
         'spec line 75; A:321'),
        ('cl168_cross_seed_s2_s3/cl168_cross.py', 'seed_window', 'womdr/wrappers.py', 'seed_window',
         'scenario unit/key, formal integer key, scenario-equal means', 'W:44,67,78-83; X A5'),
        ('cl168_cross_seed_s2_s3/cl168_cross.py', 'pair_window', 'womdr/wrappers.py', 'pair_window',
         'scenario unit/key; tie order smallest outgoing slot then incoming Track.id bytes', 'W:56-66; X A4'),
        ('cl168_cross_seed_s2_s3/cl168_cross.py', 'reconcile', 'womdr/wrappers.py', 'reconcile168',
         'N2 own-H zero exception', 'A:216; W:82'),
        ('cl176_cross_seed_additivity/cl176_cross.py', 'window_pair', 'womdr/wrappers.py', 'cl176_run',
         'scenario unit; positive-tie stop; sum of the five scenario-equal means', 'W:67-77; X A5'),
    ]
    rows = []
    for ff, fn, wf, wn, change, ref in T:
        fp = os.path.join(t5, ff)
        a = seg(fp, fn)
        b = seg(os.path.join(code, wf), wn)
        rows.append({'frozen_file': ff, 'frozen_file_sha256': fsha(fp), 'frozen_function': fn,
                     'frozen_function_sha256': a[0], 'frozen_lines': [a[1], a[2]],
                     'womdr_file': wf, 'womdr_function': wn, 'womdr_function_sha256': b[0], 'womdr_lines': [b[1], b[2]],
                     'change': change, 'spec': ref, 'frozen_file_modified': False})
    json.dump(rows, open(out, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
    for r in rows:
        print(r['frozen_file'].split('/')[-1], r['frozen_function'], (r['frozen_function_sha256'] or 'NA')[:8], '->',
              r['womdr_function'], (r['womdr_function_sha256'] or 'NA')[:8])


if __name__ == '__main__':
    main(*sys.argv[1:4])
