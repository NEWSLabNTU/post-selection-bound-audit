#!/usr/bin/env python3
"""CL447 resume of one batch whose only failure was an XCHECK shell that never produced a result (wall timeout).

Preconditions, all checked against the failed receipt of <attempt> (nothing is assumed):
  status FAILED, verification_status XCHECK_FAILED; WRITE shell exit 0 (or exit 1 with write_accept ok); EXPECT shell
  exit 0 and judgement PASS; VERIFY shell exit 0; product_checks ok; the XCHECK shell ended by the supervisor's
  wall_timeout with no xcheck.json written.
Product identity: every product file still has the size recorded by product_checks, no file was added or removed,
and 0.h5 re-hashes to the SHA recorded by the writer (gate_report.json h5 binding).
Then, under a new attempt directory (attempt+1) that points at the SAME product: the XCHECK shell (wf_xcheck from the
config) -> exit proof -> two tree snapshots + sha256 manifest -> BATCH_RECEIPT.json (PASS only if xcheck ok), with
resumed_from = the failed receipt's path and SHA and its steps carried over verbatim.  Nothing in the product is
rewritten; WRITE / EXPECT / VERIFY are not re-run.
argv: <config.json> <config-sha256> <batch-id> <failed-attempt>"""
import hashlib
import json
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True


def main(argv):
    cfg_path, cfg_sha, bid, att = argv[1], argv[2], argv[3], int(argv[4])
    here = Path(__file__).resolve().parent
    import importlib.util
    cfg = json.loads(Path(cfg_path).read_bytes())
    drv_path = cfg['wf_code']['wf_driver.py']['path']
    spec = importlib.util.spec_from_file_location('wf_driver', drv_path)
    d = importlib.util.module_from_spec(spec)
    sys.modules['wf_driver'] = d
    spec.loader.exec_module(d)
    env = d.Env(cfg_path, cfg_sha)
    entry = next(e for e in env.cfg['batches'] if e['batch_id'] == bid)
    fdir = env.runtime / bid / ('attempt-%d' % att)
    frx_path = fdir / 'BATCH_RECEIPT.json'
    frx_raw = frx_path.read_bytes()
    frx = json.loads(frx_raw)
    steps = {s['step']: s for s in frx['steps']}
    xrx = d.load_json(fdir / 'xcheck' / 'supervisor_receipt_xcheck.json') or {}
    pc = steps.get('product_checks', {}).get('result') or {}
    w = steps.get('shell_WRITE', {})
    pre = {
        'failed_status': frx.get('status') == 'FAILED' and frx.get('verification_status') == 'XCHECK_FAILED',
        'write_ok': w.get('returncode') == 0 or (w.get('returncode') == 1 and steps.get('write_accept', {}).get('ok') is True),
        'expect_ok': steps.get('shell_EXPECT', {}).get('returncode') == 0 and steps.get('expected_set_judgement', {}).get('status') == 'PASS',
        'verify_ok': steps.get('shell_VERIFY', {}).get('returncode') == 0,
        'product_checks_ok': steps.get('product_checks', {}).get('ok') is True and pc.get('ok') is True,
        'xcheck_wall_timeout_no_result': (xrx.get('stop_reason') == 'wall_timeout'
                                          and not (fdir / 'xcheck' / 'xcheck.json').exists()),
    }
    out = Path(frx['output_root'])
    sizes_now = {p.relative_to(out).as_posix(): p.stat().st_size for p in out.rglob('*') if p.is_file()}
    pre['product_sizes_unchanged'] = sizes_now == pc.get('sizes')
    gate = d.load_json(out / 'gate_report.json') or {}
    h5_sha_rec = (gate.get('h5') or {}).get('sha256')
    t0 = time.time()
    h5_sha_now = d.sha_file(out / '0.h5')
    pre['h5_sha_matches_writer'] = bool(h5_sha_rec) and h5_sha_now == h5_sha_rec
    d.log(event='resume_preconditions', batch=bid, attempt=att, pre=pre, h5_sha=h5_sha_now, hash_seconds=round(time.time() - t0, 1))
    if not all(pre.values()):
        print(json.dumps({'status': 'REFUSED', 'preconditions': pre}), flush=True)
        return 2
    b = d.Batch(env, entry, attempt=att + 1)
    b.output = out
    b.bdir.mkdir(parents=True)
    b.bcfg['output_root'] = str(out)
    b.receipt.update(output_root=str(out), resumed_from={'path': str(frx_path), 'sha256': hashlib.sha256(frx_raw).hexdigest(),
                     'reason': 'XCHECK shell wall_timeout without result; WRITE/EXPECT/VERIFY/product checks passed'},
                     resume_preconditions=pre, h5_sha256_rehashed=h5_sha_now,
                     carried_steps=frx['steps'], writer=frx.get('writer'), verification=frx.get('verification'),
                     verification_status=frx.get('verification_status'), verify=frx.get('verify'))
    t1 = time.time()
    try:
        xrun = b.shell_step('XCHECK')
        x = d.load_json(b.bdir / 'xcheck' / 'xcheck.json') or {}
        b.receipt['xcheck'] = {k: x.get(k) for k in ('ok', 'keys', 'provenance', 'records')}
        b.step('xcheck', ok=bool(x.get('ok')) and xrun['returncode'] == 0)
        if xrun['returncode'] != 0 or not x.get('ok'):
            b.receipt['verification_status'] = 'XCHECK_FAILED'
            b.receipt['stop_class'] = 'SCIENTIFIC_STOP_AND_REPORT' if x else None
            raise RuntimeError('cross-model check failed')
        b.receipt['verification_status'] = 'PASS'
        first = env.C._tree_state(out)
        time.sleep(2.0)
        second = env.C._tree_state(out)
        b.step('two_snapshots', first=first, second=second, ok=first == second)
        if first != second:
            raise RuntimeError('product tree changed between snapshots')
        b.receipt['manifest_sha256'] = env.D.sha256_manifest(out)
        b.receipt['tree_state'] = second
        b.receipt['file_sha256'] = {n: d.sha_file(out / n) for n in ('file_list.pkl', 'provenance.jsonl', 'expected_set.json',
                                                                       'verification.json')}
        b.receipt['h5_bytes'] = (out / '0.h5').stat().st_size
        b.finish(t1)
        print(json.dumps({'status': 'PASS'}), flush=True)
        return 0
    except BaseException as exc:
        b.receipt['status'] = 'FAILED'
        b.receipt['failure'] = '%s: %s' % (type(exc).__name__, exc)
        b.receipt['runs'] = b.runs
        d.write_new(b.bdir / 'BATCH_RECEIPT.json', b.receipt)
        d.append_line(env.progress, {'t': d.now_iso(), 'batch': bid, 'attempt': att + 1, 'status': 'FAILED',
                                     'failure': b.receipt['failure']})
        print(json.dumps({'status': 'FAILED', 'failure': b.receipt['failure']}), flush=True)
        return 1


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
