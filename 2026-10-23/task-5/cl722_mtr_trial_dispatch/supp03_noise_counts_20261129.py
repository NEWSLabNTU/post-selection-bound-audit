"""Compute registered model-forward rows and within-window calls from label-free N."""

import csv
import hashlib
import json
import re
from pathlib import Path


T5 = Path(__file__).resolve().parent.parent
COUNTS = 'cl135_seed2_formal_labelfree/results/sevena/out/window_details_dev_all_scoring_ego.csv'
N_WINDOW_SHA = '46241fb10578f1acacb24d0e14b6461ae1bd2f30ad8e78e07aeef648264ad1f6'
PLAN = 'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md'
FREEZE = 'cl286_noise_controls_execution/amendment02/authority/CODE_FREEZE_CL286.md'
WOMD = 'cl205_womd_training_registration/WOMD_TRAINING_REGISTRATION_v1_0_'


def read(path, expected=None):
    raw = (T5 / path).read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if expected is not None and digest != expected:
        raise ValueError(f'Unexpected source SHA-256: {path}')
    print('NOISE_SOURCE', path, digest)
    return raw.decode('utf-8').replace('\r\n', '\n')


def read_authority():
    plan = read(PLAN)
    docs = {key: read(path, sha) for key, path, sha in re.findall(
        r'^\| (NC[123]?) \| `([^`]+)` \| `([a-f0-9]{64})` \|$', plan, re.M)}
    if set(docs) != {'NC', 'NC1', 'NC2', 'NC3'}:
        raise ValueError('Missing registered source in the Wayformer source register')
    for source, phrase in (('NC1', '走同一段代码时只做一遍'), ('NC1', '不重算'), ('NC2', '不重算'),
                           ('NC3', '利用同一打分表另作的配对取数')):
        if phrase not in docs[source]:
            raise ValueError(f'Reuse clause missing in {source}')
    n1 = re.search(r'δ ∈ \{([0-9., ]+)\} m', docs['NC'])[1].split(', ')
    n2 = re.search(r'ε ∈ \{([0-9., ]+)\} m', docs['NC'])[1].split(', ')
    assert len(n1) == 4 and len(n2) == 2
    return n1, n2


def windows(ns, slots, batch):
    replacements = [slots * max(n - slots, 0) for n in ns]
    full = [1 + min(n, slots) + action for n, action in zip(ns, replacements)]
    def totals(rows):
        return {'windows': sum(x > 0 for x in rows), 'model_calls': sum((x + batch - 1) // batch for x in rows),
                'actions': sum(rows)}
    return totals(replacements), totals(full)


def arms(counts, n1, n2):
    perturb, full = counts
    for label in ('N1', 'N1b'):
        for amplitude in n1:
            yield label, amplitude, perturb
    for amplitude in n2:
        yield 'N2', amplitude, full
    yield 'R_N1_N1b_shared', '0', perturb
    yield 'V_N2', '0', full
    empty = {'windows': 0, 'model_calls': 0, 'actions': 0}
    for label in ('P_zero_input_check', 'U32_and_prefix_reuse', 'C_target_ledger_reuse'):
        yield label, 'n/a', empty


def matches_reference(output, text):
    match_r = re.search(r'一遍 N1 零幅路径，覆盖 ([\d,]+) 个可替换窗、([\d,]+) 批、([\d,]+) 行', text)
    match_v = re.search(r'每颗种子都对 ([\d,]+) 窗、([\d,]+) 批、([\d,]+) 个动作', text)
    match_n1 = re.search(r'^\| N1 \| .*? \| 4 \| ([\d,]+) 行 \| ([\d,]+)', text, re.M)
    match_n1b = re.search(r'^\| N1b \| .*? \| 4 \| ([\d,]+) 行 \| ([\d,]+)', text, re.M)
    match_n2 = re.search(r'^\| N2 \| .*? \| 2 \| ([\d,]+) 动作 \| ([\d,]+)', text, re.M)
    perturb, full = output
    compare = [('AutoBot_R', match_r, (perturb['windows'], perturb['model_calls'], perturb['actions'])),
               ('AutoBot_V', match_v, (full['windows'], full['model_calls'], full['actions'])),
               ('AutoBot_N1', match_n1, (perturb['actions'], perturb['windows'])),
               ('AutoBot_N1b', match_n1b, (perturb['actions'], perturb['windows'])),
               ('AutoBot_N2', match_n2, (full['actions'], full['windows']))]
    for label, match, actual in compare:
        reference = tuple(int(value.replace(',', '')) for value in match.groups())
        print('NOISE_ACCEPTANCE', label, 'reference=', reference, 'computed=', actual, 'match=', reference == actual)
        if reference != actual:
            raise ValueError(f'Could not reproduce {label}')


def main():
    n1, n2 = read_authority()
    ns = [int(row['N']) for row in csv.DictReader(read(COUNTS, N_WINDOW_SHA).splitlines())]
    if not ns or min(ns) < 0:
        raise ValueError('Invalid source counts')
    matches_reference(windows(ns, 14, 128), read(FREEZE))
    for slots, batch in ((14, 128), (31, 1), (31, 128)):
        counts = windows(ns, slots, batch)
        total = {'model_calls': 0, 'actions': 0}
        for arm, amplitude, observation in arms(counts, n1, n2):
            print('NOISE_ARM', json.dumps({'K': slots, 'batch': batch, 'arm': arm, 'amplitude_m': amplitude, **observation}, sort_keys=True))
            for key in total:
                total[key] += observation[key]
        print('NOISE_TOTAL', json.dumps({'K': slots, 'batch': batch, **total}, sort_keys=True))
    words = re.compile(r'noise.control|perturbation|噪声|噪音|扰动|擾動|\bN1b\b|N2 重测', re.I)
    for suffix in ('FROZEN.md', 'ADDENDUM_01.md', 'ADDENDUM_02.md', 'ADDENDUM_03.md'):
        path = WOMD + suffix
        lines = read(path).splitlines()
        print('WOMD_NOISE_REGISTRATION_SCAN', path,
              json.dumps([index for index, line in enumerate(lines, 1) if words.search(line)]))
    print('CL722_NOISE_COUNTS_PASS')


if __name__ == '__main__':
    main()
