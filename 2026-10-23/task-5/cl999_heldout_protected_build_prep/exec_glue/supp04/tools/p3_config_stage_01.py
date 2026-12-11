"""CL999A supplement 04 P3 (supplement 03 section 1 P3): the real configuration through the end of load_config only.

Runs, in the driver's order: verify_code(CODE), fix_import_path(), import load_heldout, load_config(CONFIG, SHA, LH).
Nothing after load_config runs: no loader, no ledger or cache read, no handoff decode, no forward, no seal.
A Python audit hook records every open() made inside the pass-case load_config call.
Must-fail cases (each must raise the driver's Refused inside load_config):
  config digest one hex off; each declared file's digest one hex off (one variant config per entry);
  P1: a real receipt with h5_sha256 one hex off (a) as configured, refused by the published-receipt digest pin,
      (b) with the pin for that system set to the altered file's digest in this process only, refused by the h5 rule;
  P1: the real receipt under the stand-in rule (real=False) refused because its h5_sha256 is not empty.
Writes only under OUT (must not exist). Prints one JSON document and 'CHECK P3 PASS|FAIL'. Prints no held-out content.
usage: python -I -B p3_config_stage_01.py CODE CONFIG CONFIG_SHA256 OUT
"""
import copy
import hashlib
import importlib.util
import json
import os
import sys
from pathlib import Path

CODE, CONFIG, SHA, OUT = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], Path(sys.argv[4])


def flip(h):
    return h[:-1] + ('0' if h[-1] != '0' else '1')


def main():
    OUT.mkdir()
    (OUT / 'variants').mkdir()
    spec = importlib.util.spec_from_file_location('apply_heldout_r3', CODE / 'apply_heldout_r3.py')
    drv = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(drv)
    code = drv.verify_code(CODE)
    dropped = drv.fix_import_path()
    import load_heldout as LH

    opened, active = [], [False]

    def audit(event, args):
        if active[0] and event == 'open' and args and not isinstance(args[0], int) and args[0] is not None:
            opened.append(os.fsdecode(os.fspath(args[0])))

    sys.addaudithook(audit)

    def refused(call):
        try:
            call()
        except drv.Refused as exc:
            return 'REFUSED: %s' % exc
        return 'ACCEPTED'

    active[0] = True
    config, declared, roots, splits = drv.load_config(CONFIG, SHA, LH)
    active[0] = False
    counts = {}
    for path in opened:
        counts[path] = counts.get(path, 0) + 1
    late = [Path(r) for r in config['read_roots']] + [Path(config['reference_assets_dir'])]
    under_late = sorted(p for p in counts if any(Path(p) == r or r in Path(p).parents for r in late))
    handoffs = {config['systems'][s]['handoff']['path'] for s in config['systems']}
    declared_paths = {str(p) for p in declared}
    pass_case = {'input_mode': config['input_mode'], 'handoff_mode': config['handoff_mode'],
                 'allowed_splits': list(splits), 'declared_files': len(declared), 'read_roots': [str(r) for r in roots],
                 'opens_in_load_config': dict(sorted(counts.items())),
                 'opens_outside_config_and_declared': sorted(p for p in counts if p not in declared_paths
                                                             and p != str(CONFIG)),
                 'opens_under_store_or_asset_dirs': under_late,
                 'handoff_open_counts': {h: counts.get(h, 0) for h in sorted(handoffs)}}

    base = json.loads(CONFIG.read_bytes())

    def write(name, cfg):
        raw = json.dumps(cfg, indent=1, sort_keys=True).encode('utf-8')
        path = OUT / 'variants' / (name + '.json')
        path.write_bytes(raw)
        return path, hashlib.sha256(raw).hexdigest()

    results = {'config_digest_one_hex': refused(lambda: drv.load_config(CONFIG, flip(SHA), LH))}
    for name, _ in drv.declared_entries(base):
        v = copy.deepcopy(base)
        target = dict(drv.declared_entries(v))[name]
        target['sha256'] = flip(target['sha256'])
        path, sha = write('digest_' + name, v)
        results['declared_digest_one_hex:' + name] = refused(lambda: drv.load_config(path, sha, LH))
    # P1 (a)/(b): real receipt with h5 one hex off
    sid = '20261007'
    receipt_path = Path(base['systems'][sid]['receipt']['path'])
    body = json.loads(receipt_path.read_bytes())
    body['h5_sha256'] = flip(body['h5_sha256'])
    altered = OUT / ('receipt_h5_one_hex_s%s.json' % sid)
    altered.write_bytes(json.dumps(body, separators=(',', ':')).encode('utf-8'))
    altered_sha = hashlib.sha256(altered.read_bytes()).hexdigest()
    v = copy.deepcopy(base)
    v['systems'][sid]['receipt'] = {'path': str(altered), 'sha256': altered_sha}
    path, sha = write('p1_real_receipt_h5_one_hex', v)
    results['p1_real_receipt_h5_one_hex_published_pin'] = refused(lambda: drv.load_config(path, sha, LH))
    pinned = drv.REAL_RECEIPT_SHA256[int(sid)]
    drv.REAL_RECEIPT_SHA256[int(sid)] = altered_sha
    try:
        results['p1_real_receipt_h5_one_hex_h5_rule'] = refused(lambda: drv.load_config(path, sha, LH))
    finally:
        drv.REAL_RECEIPT_SHA256[int(sid)] = pinned
    results['p1_real_receipt_under_standin_rule'] = refused(
        lambda: drv.load_receipt(base['systems'][sid]['receipt'], int(sid), False))
    accepted_again = refused(lambda: drv.load_config(CONFIG, SHA, LH))
    ok = (pass_case['allowed_splits'] == [base['authorized_split']] and not under_late
          and not pass_case['opens_outside_config_and_declared']
          and all(n == 1 for n in pass_case['handoff_open_counts'].values())
          and all(r.startswith('REFUSED') for r in results.values()) and accepted_again == 'ACCEPTED')
    print(json.dumps({'code_files_verified': len(code), 'driver_sha256': code[drv.DRIVER_NAME],
                      'import_paths_dropped': dropped, 'pass_case': pass_case, 'must_fail': results,
                      'pass_case_repeated_after_variants': accepted_again}, indent=1, sort_keys=True))
    print('CHECK P3', 'PASS' if ok else 'FAIL')
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
