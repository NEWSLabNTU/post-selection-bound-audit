#!/usr/bin/env python3
"""CL680 P2: field-by-field diff of the MTR read config against the Wayformer formal read config.

Expected MTR value of every field = MTR.yaml's top-level value if MTR.yaml sets it (model_name -> method.model_name),
else the Wayformer value; then scheme B (max_num_agents 32).  Both reference files are read and SHA-checked here.
PASS iff (a) every field of the candidate equals its expected value and (b) every field that differs from Wayformer
is one that MTR.yaml sets.  Each differing field is printed with both values and its source.
Ruling CL679 item 4 notes: map_range is equal on both sides but the manual-split branch never reads it.
Self-test (--selftest): the real config must PASS; a copy with map_range changed must FAIL with map_range listed.
usage: python p2_config.py CANDIDATE_JSON | python p2_config.py --selftest CANDIDATE_JSON
"""
import copy
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import make_mtr_config as M  # noqa: E402

INERT_UNDER_MANUAL_SPLIT = {'map_range': 'base_dataset.get_manually_split_map_data (819-947) does not read map_range'}


def flat(cfg):
    out = {}
    for k, v in cfg.items():
        if isinstance(v, dict):
            for kk, vv in v.items():
                out['%s.%s' % (k, kk)] = vv
        else:
            out[k] = v
    return out


def check(candidate):
    wf, yml, expected, sources = M.build()
    fw, fe, fc = flat(wf), flat(expected), flat(candidate)
    allowed = set(sources)
    rows, bad = [], []
    for k in sorted(set(fw) | set(fe) | set(fc)):
        w, e, c = fw.get(k, '<absent>'), fe.get(k, '<absent>'), fc.get(k, '<absent>')
        if c != e:
            bad.append('FIELD %s candidate=%r expected=%r' % (k, c, e))
        if c != w:
            src = sources.get(k, 'NOT AN MTR.yaml FIELD')
            if k not in allowed:
                bad.append('FIELD %s differs from Wayformer but MTR.yaml does not set it' % k)
            rows.append((k, w, c, src))
    same_note = [(k, fw[k], INERT_UNDER_MANUAL_SPLIT[k]) for k in INERT_UNDER_MANUAL_SPLIT if fw.get(k) == fc.get(k)]
    return rows, bad, same_note, len(set(fw) | set(fc))


def report(candidate, label):
    rows, bad, same_note, n = check(candidate)
    print('== %s: fields compared %d, differing from Wayformer %d' % (label, n, len(rows)))
    for k, w, c, src in rows:
        print('DIFF %s | wayformer=%r (wayformer_read_config.json e53e3ffa) | mtr=%r | source: %s' % (k, w, c, src))
    for k, v, why in same_note:
        print('SAME_BUT_INERT %s = %r on both sides; %s' % (k, v, why))
    for b in bad:
        print('VIOLATION', b)
    status = 'PASS' if not bad else 'FAIL'
    print('P2 %s %s' % (label, status))
    return status


def main(argv):
    if argv[1] == '--selftest':
        cand = json.loads(Path(argv[2]).read_text(encoding='utf-8'))
        s1 = report(cand, 'real')
        mutated = copy.deepcopy(cand)
        mutated['map_range'] = mutated['map_range'] + 1
        s2 = report(mutated, 'map_range_plus_1')
        ok = s1 == 'PASS' and s2 == 'FAIL'
        print('P2_SELFTEST observed real=%s mutated=%s expected real=PASS mutated=FAIL -> %s' % (s1, s2, 'OK' if ok else 'BAD'))
        return 0 if ok else 1
    cand = json.loads(Path(argv[1]).read_text(encoding='utf-8'))
    return 0 if report(cand, 'real') == 'PASS' else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv))
