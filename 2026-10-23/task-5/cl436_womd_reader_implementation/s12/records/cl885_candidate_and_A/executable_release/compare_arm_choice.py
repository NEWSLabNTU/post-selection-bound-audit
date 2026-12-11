"""Compare the fabricated ledger's serialized K association to the returned policy choice."""
import argparse
from contextlib import redirect_stdout
import csv
import io
import json
import math
from pathlib import Path
from unittest.mock import patch

import cl240_core as action
import cl298_core as kernel
from womdr import entry

from a_exec_common import PKG, SEEDS, TASK, linux, path, read, require


def dedicated_end(rows, seed, observed):
    receipts = [r for r in rows if 'arm_core_end_rss_gib' in r]
    require(len(receipts) == 1 and receipts[0]['seed'] == seed and
            type(observed) in (int, float) and math.isfinite(observed) and 0 < observed <= 12 and
            receipts[0]['arm_core_end_rss_gib'] == observed, 'comparison_kernel_end_reading')


def run(config, root, seed):
    require(Path(kernel.__file__).resolve() == PKG / 'cl298/cl298_core.py', 'comparison_kernel')
    original = kernel.score_ext
    witness = {}
    end = []
    coverage = {'acted': False, 'fallback': False, 'submenu_offset': False}

    def scoring(dev, features, baseline, observed, acts, *args, **kwargs):
        require(not witness, 'duplicate_kernel_call')
        res = original(dev, features, baseline, observed, acts, *args, **kwargs)
        end.append(res.checks['rss_gb']['end'])
        for i, acted in enumerate(res.acted['S|F0']):
            if acted:
                submenu = int(res.s_choice[i])
                ledger_rows = [j for j, kind in enumerate(acts[i]['kind']) if kind == action.A_REP]
                require(0 <= submenu < len(ledger_rows), 'comparison_submenu')
                witness[i] = ledger_rows[submenu]
                coverage['acted'] = True
                coverage['submenu_offset'] |= witness[i] != submenu
            else:
                witness[i] = -1
                coverage['fallback'] = True
        return res

    output = io.StringIO()
    try:
        with patch.object(kernel, 'score_ext', scoring), redirect_stdout(output):
            rc = entry.main(['--config', str(config), '--mode', 'standin', '--root', str(root), 'seed', str(seed)])
    finally:
        print(output.getvalue(), end='', flush=True)
    require(rc == 0 and witness, 'comparison_kernel_unobserved')
    messages = [json.loads(row) for row in output.getvalue().splitlines() if row.startswith('{')]
    dedicated_end(messages, seed, end[0])
    try:
        dedicated_end([{'seed': seed, 'wait4_maxrss_kib': round(end[0] * 1048576)}], seed, end[0])
    except ValueError:
        coverage['external_reading_refused'] = True
    require(coverage.get('external_reading_refused'), 'comparison_external_reading_accepted')
    file = path(root / f'seed/{seed}/ARM_GAINS.csv', root)
    with file.open(newline='', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    require(len(rows) == len(witness), 'comparison_arm_roster')
    final = read(path(root / f'seed/{seed}/FINAL_IDS.json', root))['ids']
    require([row['scenario_id'] for row in rows] == final, 'comparison_arm_scene_id')
    for i, row in enumerate(rows):
        require(int(row['compact_ordinal']) == i and int(row['S_F0_action_row']) == witness[i],
                'comparison_serialized_action_row')
    return coverage


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('config', type=Path)
    p.add_argument('root', type=Path)
    p.add_argument('seed', type=int, choices=SEEDS)
    a = p.parse_args()
    linux()
    scope = path(TASK / 'accept/compare')
    print(json.dumps({'status': 'pass', 'coverage': run(path(a.config, scope), path(a.root, scope), a.seed)},
                     sort_keys=True), flush=True)
